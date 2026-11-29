from roster3 import *
import sys
tag=sys.argv[1];s=(out/'war3map.j').read_text(encoding='utf8')
a={r[1]:{k:v for k,t,l,p,v,e in r[2]} for r in parse((out/'war3map.w3a').read_bytes(),True)[1]};orders={'point':['flamestrike','blizzard','shockwave','rainoffire'],'self':['thunderclap','roar','howlofterror','fanofknives'],'unit':['acidbomb','thunderbolt','doom','chainlightning']}
def campaign(field):
 lines=[]
 for j,m in enumerate(members):
  for slot,raw in enumerate(m['pages'][0][1]):
   ab=abilities[raw];v=ab['target'] if field=='shape' else a[raw]['Ncl6'];lines.append(('if' if not lines else 'elseif')+f' n=={j*4+slot} then\n    return {q(v)}')
 return jf('Test'+field,'integer n','\n'.join(lines)+'\nendif\nreturn ""','string')
qa=campaign('shape')+campaign('order')+jf('Proof','string name, string line',r'''call PreloadGenClear()
call PreloadGenStart()
call Preload(line)
call PreloadGenEnd("NazarickTests\\TAG_"+name+".txt")'''.replace('TAG',tag))+jf('WorldTest','nothing',r'''local integer tick=LoadInteger(udg_NzLedger,-750,0)+1
local integer step=tick-10
local integer j=0
local integer n
local integer hits=0
local integer id
local integer raw
local integer k
local unit c=gg_unit_U000_0163
local unit u
local unit dest
local string shape
local string errors=LoadStr(udg_NzLedger,-750,3)
local real x
local real y
call SaveInteger(udg_NzLedger,-750,0,tick)
if tick==1 then
    call Proof("boot","Runtime started")
elseif tick==5 then
    loop
        exitwhen j>=15
        call NzGate(c,NzRegionX(j),NzRegionY(j),false)
        if not IsUnitInRangeXY(c,NzRegionX(j),NzRegionY(j),380) then
            set errors=errors+" gate"+I2S(j)
        endif
        if LoadUnitHandle(udg_NzLedger,50+j,10)==null then
            set errors=errors+" residents"+I2S(j)
        endif
        set j=j+1
    endloop
    call NzGate(c,NzRegionX(0),NzRegionY(0),false)
    call WorldCouncil(902)
    call NzGate(c,NzRegionX(1),NzRegionY(1),false)
    call WorldCouncil(903)
    call WorldCouncil(904)
    call NzOpinion(1,-30)
    call WorldCouncil(905)
    if LoadInteger(udg_NzLedger,51,32)!=1 or not LoadBoolean(udg_NzLedger,51,33) or LoadInteger(udg_NzLedger,0,582)!=0 then
        set errors=errors+" council"
    endif
    call NzGate(c,NzRegionX(7),NzRegionY(7),false)
    call NzMuster()
    call Proof("world","15 gates, 15 councils, cargo, research, charter. Missed: "+errors)
elseif step>=0 and step<176 then
    set n=step/4+1
    set c=LoadUnitHandle(udg_NzLedger,4,n)
    set raw=GetUnitTypeId(c)
    if ModuloInteger(step,4)==0 then
        set j=0
        loop
            exitwhen j==10
            call CourtEquip(c,j)
            set k=0
            loop
                exitwhen k==4
                if GetUnitAbilityLevel(c,LoadInteger(udg_NzLedger,raw,j*4+k))==0 then
                    set errors=errors+" page"+I2S(n)+"/"+I2S(j)
                endif
                set k=k+1
            endloop
            set j=j+1
        endloop
        call CourtEquip(c,0)
    endif
    set id=LoadInteger(udg_NzLedger,raw,ModuloInteger(step,4))
    call UnitResetCooldown(c)
    call RemoveSavedReal(udg_NzLedger,GetHandleId(c),CourtFamily(id))
    call SetUnitInvulnerable(c,true)
    call SetUnitPosition(c,7400,2200)
    call SetUnitFacing(c,0)
    call IssueImmediateOrder(c,"stop")
    set dest=LoadUnitHandle(udg_NzLedger,-750,8)
    if dest!=null then
        call RemoveUnit(dest)
    endif
    set dest=CreateUnit(Player(PLAYER_NEUTRAL_AGGRESSIVE),'hkni',GetUnitX(c)+180.,GetUnitY(c),180.)
    call SaveUnitHandle(udg_NzLedger,-750,8,dest)
    call BlzSetUnitMaxHP(dest,300000)
    call SetWidgetLife(dest,300000)
    call BlzSetUnitWeaponBooleanField(dest,UNIT_WEAPON_BF_ATTACKS_ENABLED,0,false)
    set shape=Testshape(step)
    if shape=="point" then
        call IssuePointOrder(c,Testorder(step),GetUnitX(c)+190.,GetUnitY(c))
    elseif shape=="foe" or shape=="any" then
        call IssueTargetOrder(c,Testorder(step),dest)
    elseif shape=="ally" then
        call IssueTargetOrder(c,Testorder(step),c)
    else
        call IssueImmediateOrder(c,Testorder(step))
    endif
    if ModuloInteger(step,12)==0 then
        call Proof("progress","Dispatched "+I2S(step)+"/176")
    endif
elseif step==177 then
    set n=1
    loop
        exitwhen n>44
        set raw=NzUnitId(n)
        set j=0
        loop
            exitwhen j>=4
            set id=LoadInteger(udg_NzLedger,raw,j)
            if LoadBoolean(udg_NzLedger,-751,id) then
                set hits=hits+1
            else
                set errors=errors+" cast"+I2S(n)+"/"+I2S(j)
            endif
            set j=j+1
        endloop
        set n=n+1
    endloop
    call Proof("final","Character dispatch "+I2S(hits)+"/176. Convoys "+I2S(LoadInteger(udg_NzLedger,0,580))+". Missed: "+errors)
    call PauseTimer(GetExpiredTimer())
endif
call SaveStr(udg_NzLedger,-750,3,errors)
set c=null
set u=null
set dest=null''')
s=s.replace('function main takes',qa+'\nfunction main takes').replace('    call RunInitializationTriggers(  )','    call RunInitializationTriggers(  )\n    call TimerStart(CreateTimer(),1.1,true,function WorldTest)').replace('call CourtAct(c,u,id,x,y)','call SaveBoolean(udg_NzLedger,-751,id,true)\n        call CourtAct(c,u,id,x,y)')
p=root/'court/test.j';p.write_bytes(enc(s));subprocess.run([r'F:\Games\Battle.net\Warcraft III\_retail_\x86_64\JassHelper\pjass.exe','clean-common.j','clean-Blizzard.j',str(p)],check=True);target=root/('NewWorldQA-'+tag+'.w3x');shutil.copyfile(root/'NewWorld.w3x',target);h=opened(target,False);assert add(h,str(p),b'war3map.j',0x80000200,2,2);assert cl(h)

