from courtlib import *
from regions3 import *
def rep(s,n,new):
 pat=r'(?ms)^function '+n+r' takes .*?^endfunction'
 s,k=re.subn(pat,lambda m:new.rstrip(),s,count=1);assert k,n;return s
def lookup(n,args,rett,vals,default):
 return jf(n,args,'\n'.join(('if' if j==0 else 'elseif')+f' i=={j} then\n    return {v}' for j,v in enumerate(vals))+'\nendif\nreturn '+default,rett)
L='udg_NzLedger'
def apply(s):
 for name,ix,t in [('NzRegionX',1,'real'),('NzRegionY',2,'real'),('NzRegionName',0,'string')]:
  s=rep(s,name,lookup(name,'integer i',t,[q(v[ix]) if t=='string' else str(v[ix])+'.' for v in sites],q('Wilderness') if t=='string' else '0.'))
 extra=''
 for name,ix in [('WorldPolity',3),('WorldExport',4),('WorldTech',5),('WorldImport',6)]:
  extra+=lookup(name,'integer i','string',[q(v[ix]) for v in sites],'""')
 s=s.replace('function NzRegion takes',extra+'function NzRegion takes').replace('exitwhen i>=6\n        set d=', 'exitwhen i>=15\n        set d=').replace('5200.*5200.','7200.*7200.')
 s=s.replace('set i=i+1\n    endloop\n    set u=null\nendfunction\nfunction NzSeedWorld', 'set i=i+1\n    endloop\n    set u=null\nendfunction\nfunction NzSeedWorld')
 s=s.replace('12400,-10740','5200,1900')
 trade=jf('WorldDispatch','integer route, integer a, integer b', '''local integer k=800+route
local integer dest=LoadInteger(udg_NzLedger,k,1)
local integer leg=LoadInteger(udg_NzLedger,k,2)
local integer last=LoadInteger(udg_NzLedger,k,3)
local integer start=a
local unit u=LoadUnitHandle(udg_NzLedger,k,0)
local real x
local real y
local integer amount
if NzMood(a)=="mobilized" or NzMood(b)=="mobilized" then
    if u!=null then
        call IssueImmediateOrder(u,"stop")
    endif
    return
endif
if u==null or GetWidgetLife(u)<=.405 then
    if NzClock()<LoadReal(udg_NzLedger,k,4) then
        return
    endif
    set u=CreateUnit(Player(PLAYER_NEUTRAL_PASSIVE),'hbew',NzRegionX(a)+290,NzRegionY(a)+210,0)
    call SetUnitMoveSpeed(u,365)
    call SaveUnitHandle(udg_NzLedger,k,0,u)
    call SaveInteger(udg_NzLedger,k,1,b)
    call SaveInteger(udg_NzLedger,k,2,1)
    call SaveReal(udg_NzLedger,k,4,NzClock()+90.)
    set dest=b
    set leg=1
endif
set x=LoadReal(udg_NzLedger,k,20+leg*2)
set y=LoadReal(udg_NzLedger,k,21+leg*2)
if IsUnitInRangeXY(u,x,y,490) then
    if (leg==last and dest==b) or (leg==0 and dest==a) then
        if dest==a then
            set start=b
        endif
        set amount=1+LoadInteger(udg_NzLedger,50+start,32)
        if WorldExport(start)==WorldImport(dest) then
            set amount=amount+2
        endif
        if LoadBoolean(udg_NzLedger,50+dest,33) then
            set amount=amount+2
            call SetPlayerState(Player(5),PLAYER_STATE_RESOURCE_GOLD,GetPlayerState(Player(5),PLAYER_STATE_RESOURCE_GOLD)+75*amount)
        endif
        call SaveInteger(udg_NzLedger,50+dest,31,IMinBJ(99,amount+LoadInteger(udg_NzLedger,50+dest,31)))
        call SaveInteger(udg_NzLedger,0,580,1+LoadInteger(udg_NzLedger,0,580))
        call NzOpinion(dest,-3)
        set dest=start
        call SaveInteger(udg_NzLedger,k,1,dest)
    endif
    if dest==a then
        set leg=leg-1
    else
        set leg=leg+1
    endif
    call SaveInteger(udg_NzLedger,k,2,leg)
    set x=LoadReal(udg_NzLedger,k,20+leg*2)
    set y=LoadReal(udg_NzLedger,k,21+leg*2)
endif
call IssuePointOrder(u,"move",x,y)
set u=null''')
 s=rep(s,'NzRoute',trade)
 init=[];run=[]
 for k,((a,b),path) in enumerate(zip(routes,roadpaths)):
  init.append(f'call SaveInteger({L},{800+k},3,{len(path)-1})')
  for j,(x,y) in enumerate(path):init.extend([f'call SaveReal({L},{800+k},{20+2*j},{x+290 if j in (0,len(path)-1) else x}.)',f'call SaveReal({L},{800+k},{21+2*j},{y+210 if j in (0,len(path)-1) else y}.)'])
  run.append(f'call WorldDispatch({k},{a},{b})')
 s=rep(s,'NzFrontierTick',jf('WorldRoads','nothing','\n'.join(init))+jf('NzFrontierTick','nothing','\n'.join(run)))
 s=s.replace('exitwhen i>=6\n        set k=50+i','exitwhen i>=15\n        set k=50+i')
 # Stagger settlement construction. Keep each individual callback well inside the VM operation limit.
 architecture=[('htow','hhou','hhou'),('hcas','hbar','hbla'),('ogre','otto','owtw'),('hwtw','hbar','owtw'),('nnsg','nnfm','nnfm'),('hcas','hars','harm'),('hcas','hhou','hgra'),('unpl','ugrv','usap'),('halt','hctw','hhou'),('hkee','hgtw','hbar'),('harm','hbla','hgtw'),('etoe','eden','emow'),('hkee','hwtw','hbar'),('ogre','obea','otrb'),('etol','eaom','emow')]
 unitdb=record('unit')
 for row in architecture:
  for raw in row:assert raw in unitdb,raw
 seed=r'''local integer r=LoadInteger(udg_NzLedger,0,581)
local integer n=0
local real x=NzRegionX(r)
local real y=NzRegionY(r)
local unit u
local integer hall
local integer work
local integer home
local player p=Player(PLAYER_NEUTRAL_PASSIVE)
ARCH
call CreateUnit(p,hall,x-930,y+860,270)
call CreateUnit(p,work,x+950,y-800,180)
loop
    exitwhen n>=4
    call CreateUnit(p,home,x+Cos(.6+n*1.57)*1260,y+Sin(.6+n*1.57)*1260,270)
    set n=n+1
endloop
set n=0
loop
    exitwhen n>=5
    if ModuloInteger(n,2)==0 then
        set u=CreateUnit(p,'nvil',x-390+n*160,y-200,70)
    else
        set u=CreateUnit(p,'nvlw',x-390+n*160,y-200,110)
    endif
    call SaveUnitHandle(udg_NzLedger,50+r,10+n,u)
    call SaveInteger(udg_NzLedger,GetHandleId(u),588,r+1)
    set n=n+1
endloop
set u=CreateUnit(p,'hpea',x+130,y-310,70)
call SaveUnitHandle(udg_NzLedger,50+r,20,u)
call SaveInteger(udg_NzLedger,GetHandleId(u),588,r+1)
call SaveInteger(udg_NzLedger,50+r,31,4)
if r!=7 and (r==2 or r==3 or r==13) then
    call SaveUnitHandle(udg_NzLedger,50+r,21,CreateUnit(Player(PLAYER_NEUTRAL_AGGRESSIVE),'nban',x+1540,y+890,180))
endif
call SaveInteger(udg_NzLedger,0,581,r+1)
if r==14 then
    call DestroyTimer(GetExpiredTimer())
    call NzFrontierTick()
endif
set u=null
set p=null'''.replace('ARCH','\n'.join(('if' if i==0 else 'elseif')+f" r=={i} then\n    set hall='{a}'\n    set work='{b}'\n    set home='{c}'" for i,(a,b,c) in enumerate(architecture))+'\nendif')
 s=rep(s,'NzSeedWorld',jf('WorldFound','nothing',seed)+jf('NzSeedWorld','nothing','call WorldRoads()\ncall TimerStart(CreateTimer(),.15,true,function WorldFound)\ncall TimerStart(CreateTimer(),4.,true,function NzFrontierTick)\ncall TimerStart(CreateTimer(),15.,true,function NzPulseWorld)'))
 s=s.replace('call NzFrontierTick()\n    loop','loop')
 s=s.replace('if i>=2 and ModuloInteger(tick,4)==0 then','if (i==2 or i==3 or i==13) and ModuloInteger(tick,4)==0 then').replace('x+920,y+420','x+1540,y+890')
 s=rep(s,'NzReport',jf('NzReport','nothing','local integer r=NzRegion(GetUnitX(gg_unit_U000_0163),GetUnitY(gg_unit_U000_0163))\ncall NzSay("Completed caravan deliveries: "+I2S(LoadInteger(udg_NzLedger,0,580)))\nif r>=0 then\n    call NzSay(NzRegionName(r)+" | "+WorldPolity(r)+" | "+NzMood(r)+". Stores: "+I2S(LoadInteger(udg_NzLedger,50+r,31))+" | "+WorldTech(r)+" "+I2S(LoadInteger(udg_NzLedger,50+r,32))+"/3.")\n    call NzSay("Exports "+WorldExport(r)+". Seeks "+WorldImport(r)+". Visit the square and type -talk.")\nendif'))
 a=s.index('    elseif page==4 then',s.index('function NzMenu '));b=s.index('    elseif page==5 then',a)
 s=s[:a]+''.join('    elseif page=='+str(page)+' then\n        call DialogSetMessage(d,"New World | '+title+'")\n'+''.join(f'        call NzButton(d,{q(sites[j][0])},{400+j})\n' for j in rg)+f'        call NzButton(d,"{label}",{nextp})\n' for page,title,rg,label,nextp in [(4,'frontier and capitals',range(8),'Outer realms',24),(24,'outer realms',range(8,15),'Frontier and capitals',4)])+s[b:]
 a=s.index('    elseif a>=400 and');b=s.index('    elseif a==500',a)
 s=s[:a]+'''    elseif a>=400 and a<415 then
        set i=a-400
        call NzGate(gg_unit_U000_0163,NzRegionX(i),NzRegionY(i),true)
'''+s[b:]
 s=s.replace('function NzClick takes',jf('WorldCouncil','integer act',r'''local unit c=gg_unit_U000_0163
local integer r=NzRegion(GetUnitX(c),GetUnitY(c))
local integer k=50+r
local integer stock=LoadInteger(udg_NzLedger,k,31)
local integer tier=LoadInteger(udg_NzLedger,k,32)
local integer cargo=LoadInteger(udg_NzLedger,0,582)-1
local dialog d=LoadDialogHandle(udg_NzLedger,0,30)
local integer j=0
local boolean found=false
local unit u
if r>=0 then
    loop
        exitwhen j>=5
        set u=LoadUnitHandle(udg_NzLedger,k,10+j)
        if GetWidgetLife(u)>.405 and IsUnitInRange(c,u,1450) then
            set found=true
        endif
        set j=j+1
    endloop
endif
if not found then
    call NzSay("An audience needs a living local resident within 1,450 range of Ainz.")
elseif act==0 then
    call DialogClear(d)
    call FlushChildHashtable(udg_NzLedger,7)
    call DialogSetMessage(d,NzRegionName(r)+" | "+NzMood(r)+"|n"+WorldPolity(r)+" | Stores "+I2S(stock))
    call NzButton(d,"Ask about work and markets",901)
    call NzButton(d,"Collect "+WorldExport(r),902)
    call NzButton(d,"Deliver "+WorldImport(r),903)
    call NzButton(d,"Fund "+WorldTech(r)+" ("+I2S(tier)+"/3)",904)
    call NzButton(d,"Negotiate a trade charter",905)
    call NzButton(d,"Distribute relief supplies",502)
    call NzButton(d,"Leave",0)
    call DialogDisplay(Player(5),d,true)
elseif act==901 then
    call NzReport()
    if cargo>=0 then
        call NzSay("Your wagon carries "+WorldExport(cargo)+" from "+NzRegionName(cargo)+".")
    endif
elseif act==902 then
    if cargo>=0 then
        call NzSay("Your wagon already carries "+WorldExport(cargo)+".")
    elseif stock<1 or NzMood(r)=="mobilized" then
        call NzSay("The market cannot spare a shipment.")
    else
        call SaveInteger(udg_NzLedger,0,582,r+1)
        call SaveInteger(udg_NzLedger,k,31,stock-1)
        call NzSay("Loaded "+WorldExport(r)+". Deliver to a region seeking this commodity.")
    endif
elseif act==903 then
    if cargo<0 then
        call NzSay("Collect an export from another settlement first.")
    elseif r==cargo then
        call SaveInteger(udg_NzLedger,0,582,0)
        call SaveInteger(udg_NzLedger,k,31,stock+1)
        call NzSay("The cargo was returned to the local market.")
    elseif WorldExport(cargo)!=WorldImport(r) then
        call NzSay("The council is seeking "+WorldImport(r)+".")
    else
        call SaveInteger(udg_NzLedger,0,582,0)
        call SaveInteger(udg_NzLedger,k,31,IMinBJ(99,stock+7))
        call NzOpinion(r,-15)
        call NzOpinion(cargo,-5)
        call NzSay("Shipment received. Both settlements recognize your service.")
    endif
elseif act==904 then
    if tier>=3 or stock<5 or NzMood(r)=="mobilized" then
        call NzSay("Research needs five stores, a calm district and an unfinished project.")
    else
        call SaveInteger(udg_NzLedger,k,31,stock-5)
        call SaveInteger(udg_NzLedger,k,32,tier+1)
        call NzOpinion(r,-5)
        call NzSay(WorldTech(r)+" advanced. Outgoing caravans now carry more supplies.")
    endif
elseif act==905 then
    if NzMood(r)!="welcoming" then
        call NzSay("The council requires welcoming relations. Deliver aid or their requested goods.")
    elseif LoadBoolean(udg_NzLedger,k,33) then
        call NzSay("Your charter is already in force.")
    else
        call SaveBoolean(udg_NzLedger,k,33,true)
        call NzSay("Charter sealed. Arriving caravans deliver two extra stores and pay tribute.")
    endif
endif
set d=null
set u=null
set c=null''')+'function NzClick takes')
 s=s.replace('if a>=1 and a<100 then','if a>=901 and a<=905 then\n        call WorldCouncil(a)\n    elseif a>=1 and a<100 then')
 s=s.replace('if s=="-book" then','if s=="-talk" then\n        call WorldCouncil(0)\n    elseif s=="-book" then')
 s=s.replace('call DisableTrigger(gg_trg_rise)','call DisableTrigger(gg_trg_give_ainz_gold)\n    call DisableTrigger(gg_trg_rise)')
 return s


