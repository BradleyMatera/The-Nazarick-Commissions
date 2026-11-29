from game import *
regions=[('Carne Village',5200,5500),('E-Rantel',-11100,12000),('Tob Forest',-4300,21400),('Katze Plains',20300,-4900),('Lizardman Wetlands',18800,21300),('Royal March',23300,5900)]
for n,t in [('NzRegionX',1),('NzRegionY',2),('NzRegionName',0)]:
 code+=lookup(n,'integer i','string' if t==0 else 'real','i',[(str(j),q(v[t]) if t==0 else str(v[t])+'.') for j,v in enumerate(regions)],'""' if t==0 else '0.')
world=r'''function NzRegion takes real x, real y returns integer
    local integer i=0
    local integer closest=-1
    local real d
    local real best=5200.*5200.
    loop
        exitwhen i>=6
        set d=(x-NzRegionX(i))*(x-NzRegionX(i))+(y-NzRegionY(i))*(y-NzRegionY(i))
        if d<best then
            set closest=i
            set best=d
        endif
        set i=i+1
    endloop
    return closest
endfunction
function NzMood takes integer r returns string
    local integer v=LoadInteger(udg_NzLedger,50+r,0)
    if v>=65 then
        return "mobilized"
    elseif v>=25 then
        return "alarmed"
    elseif v<=-20 then
        return "welcoming"
    endif
    return "watchful"
endfunction
function NzOpinion takes integer r, integer delta returns nothing
    local integer k=50+r
    local string old
    local string mood
    local integer i=0
    local unit u
    local real x
    local real y
    if r<0 then
        return
    endif
    set old=NzMood(r)
    call SaveInteger(udg_NzLedger,k,0,IMaxBJ(-60,IMinBJ(100,LoadInteger(udg_NzLedger,k,0)+delta)))
    set mood=NzMood(r)
    if mood!=old then
        set x=NzRegionX(r)
        set y=NzRegionY(r)
        call NzSay(NzRegionName(r)+" is now "+mood+".")
        if mood=="mobilized" and NzClock()>=LoadReal(udg_NzLedger,k,2) then
            call SaveReal(udg_NzLedger,k,2,NzClock()+60)
            call NzFormation(Player(PLAYER_NEUTRAL_AGGRESSIVE),'hkni',3,x+450,y,110,75)
            call NzFormation(Player(PLAYER_NEUTRAL_AGGRESSIVE),'hrif',5,x+450,y,200,75)
        elseif mood=="welcoming" and NzClock()>=LoadReal(udg_NzLedger,k,3) then
            call SaveReal(udg_NzLedger,k,3,NzClock()+120)
            call NzFormation(Player(5),'nzDD',3,x,y,120,0)
            call NzSay("Three local volunteers have joined your banner.")
        endif
        loop
            exitwhen i>=5
            set u=LoadUnitHandle(udg_NzLedger,k,10+i)
            if u!=null and GetWidgetLife(u)>.405 then
                if mood=="alarmed" or mood=="mobilized" then
                    call IssuePointOrder(u,"move",x-680+i*75,y+690)
                else
                    call IssuePointOrder(u,"move",x-270+i*120,y-170)
                endif
            endif
            set i=i+1
        endloop
    endif
    set u=null
endfunction
function NzWitnessDeath takes nothing returns nothing
    local unit u=GetTriggerUnit()
    local integer r=NzRegion(GetUnitX(u),GetUnitY(u))
    local unit killer=GetKillingUnit()
    if r>=0 and killer!=null and GetOwningPlayer(killer)==Player(5) then
        if GetOwningPlayer(u)==Player(PLAYER_NEUTRAL_PASSIVE) then
            call NzOpinion(r,22)
        elseif GetUnitTypeId(u)=='nban' or GetUnitTypeId(u)=='nwlg' then
            call NzOpinion(r,-7)
        endif
    endif
    set killer=null
    set u=null
endfunction
function NzPulseWorld takes nothing returns nothing
    local integer i=0
    local integer k
    local integer v
    local integer tick=LoadInteger(udg_NzLedger,0,41)+1
    local unit u
    local real x
    local real y
    call SaveInteger(udg_NzLedger,0,41,tick)
    loop
        exitwhen i>=6
        set k=50+i
        set x=NzRegionX(i)
        set y=NzRegionY(i)
        set v=LoadInteger(udg_NzLedger,k,0)
        if v>0 then
            call NzOpinion(i,-2)
        elseif v<0 then
            call NzOpinion(i,1)
        endif
        set u=LoadUnitHandle(udg_NzLedger,k,20)
        if GetWidgetLife(u)>.405 then
            if NzMood(i)=="alarmed" or NzMood(i)=="mobilized" then
                call IssuePointOrder(u,"move",x-600,y+650)
            elseif ModuloInteger(tick,2)==0 then
                call IssuePointOrder(u,"move",x-760,y-310)
            else
                call IssuePointOrder(u,"move",x+820,y+290)
            endif
        elseif ModuloInteger(tick,8)==0 then
            call SaveUnitHandle(udg_NzLedger,k,20,CreateUnit(Player(PLAYER_NEUTRAL_PASSIVE),'hpea',x,y,90))
        endif
        if i>=2 and ModuloInteger(tick,4)==0 then
            set u=LoadUnitHandle(udg_NzLedger,k,21)
            if GetWidgetLife(u)<=.405 then
                call SaveUnitHandle(udg_NzLedger,k,21,CreateUnit(Player(PLAYER_NEUTRAL_AGGRESSIVE),'nban',x+920,y+420,180))
            endif
        endif
        set i=i+1
    endloop
    set u=null
endfunction
function NzSeedWorld takes nothing returns nothing
    local integer i=0
    local integer j
    local real x
    local real y
    loop
        exitwhen i>=6
        set x=NzRegionX(i)
        set y=NzRegionY(i)
        set j=0
        loop
            exitwhen j>=5
            if ModuloInteger(j,2)==0 then
                call SaveUnitHandle(udg_NzLedger,50+i,10+j,CreateUnit(Player(PLAYER_NEUTRAL_PASSIVE),'nvil',x-270+j*120,y-170,70))
            else
                call SaveUnitHandle(udg_NzLedger,50+i,10+j,CreateUnit(Player(PLAYER_NEUTRAL_PASSIVE),'nvlw',x-270+j*120,y-170,110))
            endif
            set j=j+1
        endloop
        call SaveUnitHandle(udg_NzLedger,50+i,20,CreateUnit(Player(PLAYER_NEUTRAL_PASSIVE),'hpea',x+80,y-320,70))
        if i>=2 then
            call SaveUnitHandle(udg_NzLedger,50+i,21,CreateUnit(Player(PLAYER_NEUTRAL_AGGRESSIVE),'nban',x+920,y+420,180))
        endif
        set i=i+1
    endloop
    call NzFormation(Player(0),'hfoo',32,20300,-4000,520,0)
    call NzFormation(Player(0),'hkni',8,23300,6800,280,0)
    call NzFormation(Player(2),'nmyr',12,19500,22200,350,0)
    call NzFormation(Player(PLAYER_NEUTRAL_AGGRESSIVE),'nwlg',9,-3150,22000,380,0)
    call TimerStart(CreateTimer(),15,true,function NzPulseWorld)
endfunction
function NzReport takes nothing returns nothing
    local integer i=0
    loop
        exitwhen i>=6
        call NzSay(NzRegionName(i)+"  |  "+NzMood(i)+" ("+I2S(LoadInteger(udg_NzLedger,50+i,0))+")")
        set i=i+1
    endloop
endfunction
'''
code+=world
names=['Ainz Ooal Gown','Albedo','Aura Bella Fiora','Mare Bello Fiore','Cocytus','Demiurge','Shalltear Bloodfallen','Sebas Tian',"Pandora's Actor"]+[m[0] for m in maids]+[m[1] for m in extras]
raws=['U000']+[m[0] for m in guard]+[f'EM0{j}' for j in range(6)]+[m[0] for m in extras]
existing=['U000_0163','N000_0165','E000_0166','E001_0167','N001_0169','E002_0168','E003_0170','H000_0172','H001_0171']+[f'EM0{j}_{num}' for j,num in enumerate(['0173','0174','0227','0228','0229','0230'])]
code+=lookup('NzName','integer i','string','i',[(str(i),q(n)) for i,n in enumerate(names)],'""')
code+=lookup('NzUnitId','integer i','integer','i',[(str(i),"'"+n+"'") for i,n in enumerate(raws)],'0')
code+=func('NzRecall','integer i, boolean mass',r'''local unit c=gg_unit_U000_0163
local unit u=LoadUnitHandle(udg_NzLedger,4,i)
local real x=GetUnitX(c)+Cos(i*2.39996)*(140+53*SquareRoot(i))
local real y=GetUnitY(c)+Sin(i*2.39996)*(140+53*SquareRoot(i))
if u==null or GetUnitTypeId(u)==0 or (GetWidgetLife(u)<=.405 and not IsUnitType(u,UNIT_TYPE_HERO)) then
    set u=CreateUnit(Player(5),NzUnitId(i),x,y,GetUnitFacing(c))
    call SaveUnitHandle(udg_NzLedger,4,i,u)
elseif GetWidgetLife(u)<=.405 then
    call ReviveHero(u,x,y,true)
else
    call SetUnitPosition(u,x,y)
endif
if not mass then
    call NzSay(NzName(i)+" has answered the gate.")
    call NzFx(FX_BLINK,x,y,1.3)
endif
set c=null
set u=null''')
code+=func('NzMuster','nothing','local integer i=1\nloop\n    exitwhen i>='+str(len(names))+'\n    call NzRecall(i,true)\n    set i=i+1\nendloop\ncall NzSeal(GetUnitX(gg_unit_U000_0163),GetUnitY(gg_unit_U000_0163),550,1.6,200,145,255)\ncall NzSay("The court and its allies have assembled.")')
packs=[('Death Legion',[('nzD1',3),('nzD2',5),('nzD4',4)]),('Lich Retinue',[('nzD3',4),('nzD5',2),('nzD7',2)]),('Doom Guard',[('nzD6',2),('nzDC',5)]),('Dark Young',[('nzD8',1)]),('Goblin Company',[('nzDD',10),('nzDE',6)]),('Beast Pack',[('nzDF',6)]),('Celestial Host',[('nzD9',6)]),('Elemental Host',[('nzDA',4),('nzD7',3)])]
code+=func('NzLegion','integer p','local unit c=gg_unit_U000_0163\nlocal real x=GetUnitX(c)\nlocal real y=GetUnitY(c)\n'+branch('p',[(str(i),'\n'.join(army(a,n,180+j*125,0) for j,(a,n) in enumerate(lst))+'\ncall NzSay('+q(title+' has crossed the gate.')+')') for i,(title,lst) in enumerate(packs)])+'\ncall NzSeal(x,y,350.,1.3,155,90,195)\nset c=null')
# Button actions are IDs. One dialog & one event registration for the player's lifetime.
code+=func('NzButton','dialog d, string title, integer action','local button b=DialogAddButton(d,title,0)\ncall SaveInteger(udg_NzLedger,7,GetHandleId(b),action)\nset b=null')
menus={1:('Grimoire | pages I - VIII',[(n,100+i) for i,(n,s) in enumerate(books[:8])]+[('More pages',19)]),19:('Grimoire | pages IX - X',[(n,108+i) for i,(n,s) in enumerate(books[8:])]+[('Previous pages',1)]),2:('Gate of Nazarick',[]),3:('Army gates',[(n,300+i) for i,(n,_) in enumerate(packs)]),4:('Gate atlas',[(n,400+i) for i,(n,_,_) in enumerate(regions)]+[('Throne room',406)]),5:('Nazarick command',[('Prepare spells',1),('Named summons',2),('Army gates',3),('Travel atlas',4),('Regional reports',501),('Aid local settlement',502)])}
for j,(label,indices) in enumerate([('Guardians and officers',range(1,9)),('Pleiades',range(9,15))]+[(f'Court and allies {c+1}',range(15+c*7,min(len(names),22+c*7))) for c in range((len(names)-15+6)//7)]):
 menus[2][1].append((label,10+j));menus[10+j]=(label,[(names[i],200+i) for i in indices])
menus[2][1].extend([('Muster everyone',500),('Army formations',3)])
code+=func('NzMenu','integer page','local dialog d=LoadDialogHandle(udg_NzLedger,0,30)\ncall DialogClear(d)\ncall FlushChildHashtable(udg_NzLedger,7)\n'+branch('page',[(str(p),'call DialogSetMessage(d,'+q(title)+')\n'+'\n'.join('call NzButton(d,'+q(n)+','+str(a)+')' for n,a in opts)) for p,(title,opts) in menus.items()])+'\ncall NzButton(d,"Close",0)\ncall DialogDisplay(Player(5),d,true)\nset d=null')
code+=func('NzAid','nothing',r'''local unit c=gg_unit_U000_0163
local integer r=NzRegion(GetUnitX(c),GetUnitY(c))
local integer gold=GetPlayerState(Player(5),PLAYER_STATE_RESOURCE_GOLD)
if r<0 then
    call NzSay("Travel to a settlement to send aid.")
elseif gold<250 then
    call NzSay("Relief supplies cost 250 gold.")
elseif NzClock()<LoadReal(udg_NzLedger,50+r,4) then
    call NzSay("The previous shipment is still being distributed.")
else
    call SetPlayerState(Player(5),PLAYER_STATE_RESOURCE_GOLD,gold-250)
    call SaveReal(udg_NzLedger,50+r,4,NzClock()+12)
    call NzOpinion(r,-24)
    call NzSay("Relief supplies delivered to "+NzRegionName(r)+".")
endif
set c=null''')
code+=func('NzClick','nothing',r'''local integer a=LoadInteger(udg_NzLedger,7,GetHandleId(GetClickedButton()))
local integer i
if a>=1 and a<100 then
    call NzMenu(a)
elseif a>=100 and a<110 then
    call NzPage(a-100)
    call NzSay("Grimoire prepared. Select Ainz and use Q, W, E or R.")
elseif a>=200 and a<300 then
    call NzRecall(a-200,false)
elseif a>=300 and a<308 then
    call NzLegion(a-300)
elseif a>=400 and a<=406 then
    set i=a-400
    if i==6 then
        call NzGate(gg_unit_U000_0163,12400,-10740,true)
    else
        call NzGate(gg_unit_U000_0163,NzRegionX(i),NzRegionY(i),true)
    endif
elseif a==500 then
    call NzMuster()
elseif a==501 then
    call NzReport()
elseif a==502 then
    call NzAid()
endif''')
code+=func('NzChat','nothing',r'''local string s=StringCase(GetEventPlayerChatString(),false)
local integer page
if s=="-book" then
    call NzMenu(1)
elseif SubString(s,0,6)=="-book " then
    set page=S2I(SubString(s,6,StringLength(s)))
    if page>=1 and page<=10 then
        call NzPage(page-1)
    endif
elseif s=="-summon" then
    call NzMenu(2)
elseif s=="-army" then
    call NzMenu(3)
elseif s=="-atlas" then
    call NzMenu(4)
elseif s=="-muster" then
    call NzMuster()
elseif s=="-world" then
    call NzReport()
elseif s=="-aid" then
    call NzAid()
elseif s=="-rise" then
    call NzLegion(0)
elseif s=="-nazarick" then
    call NzMenu(5)
elseif s=="-ainz" then
    if GetWidgetLife(gg_unit_U000_0163)<=.405 then
        call ReviveHero(gg_unit_U000_0163,12400,-10740,true)
    endif
    call SelectUnitForPlayerSingle(gg_unit_U000_0163,Player(5))
    call PanCameraToTimedForPlayer(Player(5),GetUnitX(gg_unit_U000_0163),GetUnitY(gg_unit_U000_0163),.3)
endif''')
code+=transform(play)

