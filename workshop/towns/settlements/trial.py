from build import *
tag=sys.argv[1]
officers=list(range(1,45)) if tag in ('ThreeCitiesRoster','ThreeCitiesLedger') else [1,2,3,4,5,6,7,10,11,15]
order=[(r,j,levy) for levy in (0,1) for j in officers for r in (0,1,6)]
def wrap(name,body):return 'function '+name+' takes nothing returns nothing\n'+body+'\nendfunction\n'
s=(out/'war3map.j').read_text(encoding='utf8')
log='function STLog takes string key,string value returns nothing\ncall PreloadGenClear()\ncall PreloadGenStart()\ncall Preload(value)\ncall PreloadGenEnd("NazarickTests\\\\'+tag+'_"+key+".txt")\nendfunction\n'
qa=r'''local integer t=LoadInteger(udg_NzLedger,-23200,0)
local integer idx=t/3
local integer phase=ModuloInteger(t,3)
local integer r
local integer i
local integer b
local integer k
local integer stance
local integer m
local integer defects=0
local integer probe
local unit u
local unit p
local real x
local real y
call SaveInteger(udg_NzLedger,-23200,0,t+1)
if t<180 then
    set r=LoadInteger(udg_NzLedger,-23201,idx)
    set i=LoadInteger(udg_NzLedger,-23202,idx)
    set b=-23100-r
    set k=DCKey(r)
    if phase==0 then
        call DCRemoteOrder("-send "+I2S(i)+" "+I2S(r+1)+VaultChoice(idx>=30," levy"," aid"))
        set u=LoadUnitHandle(udg_NzLedger,b,2)
        call SaveReal(udg_NzLedger,-23205,idx,GetUnitX(u))
        call SaveReal(udg_NzLedger,-23206,idx,GetUnitY(u))
    elseif phase==1 then
        set stance=LoadInteger(udg_NzLedger,b,21)
        set m=0
        loop
            exitwhen m==3
            set u=LoadUnitHandle(udg_NzLedger,b,m)
            set probe=LoadInteger(udg_NzLedger,b,40+m)
            if u==null or (GetUnitCurrentOrder(u)!=OrderId("move") and not IsUnitInRangeXY(u,LoadReal(udg_NzLedger,b,10+probe),LoadReal(udg_NzLedger,b,14+probe),155.)) then
                set defects=defects+1
            endif
            set m=m+1
        endloop
        call STLog("case"+I2S(idx),I2S(r)+"|"+I2S(LoadInteger(udg_NzLedger,k,1))+"|"+I2S(stance)+"|"+I2S(LoadInteger(udg_NzLedger,b,22))+"|"+I2S(defects)+"|"+LoadStr(udg_NzLedger,b,23))
    else
        call DCRemoteOrder("-recall "+I2S(i))
        call STLog("return"+I2S(idx),I2S(LoadInteger(udg_NzLedger,b,22))+"|"+I2S(LoadInteger(udg_NzLedger,k,1)))
    endif
elseif t<204 then
    set idx=(t-180)/2
    set x=LoadReal(udg_NzLedger,-23207,idx)
    set y=LoadReal(udg_NzLedger,-23208,idx)
    if ModuloInteger(t,2)==0 then
        call ClearSelection()
        call ClearTextMessages()
        call SetCameraField(CAMERA_FIELD_ROTATION,90.,0.)
        call SetCameraField(CAMERA_FIELD_ANGLE_OF_ATTACK,317.,0.)
        call SetCameraField(CAMERA_FIELD_TARGET_DISTANCE,I2R(LoadInteger(udg_NzLedger,-23209,idx)),0.)
        call SetCameraField(CAMERA_FIELD_ZOFFSET,70.,0.)
        call SetCameraPosition(x,y)
    else
        call STLog("frame",I2S(idx)+"_stand")
    endif
elseif t==204 then
    call DCRemoteOrder("-send 10 1 aid")
    call DCRemoteOrder("-send 11 2 aid")
    call DCRemoteOrder("-send 7 7 aid")
elseif t>205 then
    // Allow the normal commission scheduler and movement to run without interventions.
    set m=0
    loop
        exitwhen m==3
        set r=IntegerTertiaryOp(m==2,6,m)
        if LoadInteger(udg_NzLedger,-23100-r,25)>0 then
            set defects=defects+1
        endif
        set m=m+1
    endloop
    if defects==3 or t==530 then
        set m=0
        loop
            exitwhen m==3
            set r=IntegerTertiaryOp(m==2,6,m)
            set b=-23100-r
            set k=DCKey(r)
            set p=LoadUnitHandle(udg_NzLedger,k,0)
            call STLog("earned"+I2S(r),I2S(LoadInteger(udg_NzLedger,b,25))+"|"+I2S(LoadInteger(udg_NzLedger,k,2))+"|"+LoadStr(udg_NzLedger,k,15))
            call SetUnitPosition(gg_unit_U000_0163,GetUnitX(p)+65.,GetUnitY(p))
            call SetWidgetLife(gg_unit_U000_0163,.4*BlzGetUnitMaxHP(gg_unit_U000_0163))
            call SetUnitState(gg_unit_U000_0163,UNIT_STATE_MANA,10.)
            call StreetSupply(r)
            call STLog("service"+I2S(r),R2S(GetWidgetLife(gg_unit_U000_0163)/BlzGetUnitMaxHP(gg_unit_U000_0163))+"|"+R2S(GetUnitState(gg_unit_U000_0163,UNIT_STATE_MANA))+"|"+I2S(IntegerTertiaryOp(LoadFogModifierHandle(udg_NzLedger,b,28)!=null,1,0))+"|"+I2S(IntegerTertiaryOp(LoadReal(udg_NzLedger,b,27)>NzClock(),1,0)))
            call DCRemoteOrder("-recall "+I2S(LoadInteger(udg_NzLedger,k,1)))
            set m=m+1
        endloop
        call STLog("done","60 dispatches and 3 district services")
        call PauseTimer(GetExpiredTimer())
    endif
endif
set u=null
set p=null'''
views=[(0,-33,315,1350),(0,-1220,945,2530),(0,850,-900,1570),(0,0,0,4300),(1,450,-600,1640),(1,-1560,1410,2370),(1,1710,910,1610),(1,0,0,5050),(6,-982,1240,1900),(6,610,1100,1520),(6,675,-1010,1850),(6,-920,-735,2050)]
views[7]=(1,190,-240,3450)
views[10]=(6,670,-1575,1680)
cfg=[]
for n,(r,j,lv) in enumerate(order):cfg+= [f'call SaveInteger(udg_NzLedger,-23201,{n},{r})',f'call SaveInteger(udg_NzLedger,-23202,{n},{j})']
for n,(r,x,y,dist) in enumerate(views):cfg.extend([f'call SaveReal(udg_NzLedger,-23207,{n},{centers[r][0]+x}.)',f'call SaveReal(udg_NzLedger,-23208,{n},{centers[r][1]+y}.)',f'call SaveInteger(udg_NzLedger,-23209,{n},{dist})'])
extension=''
if len(officers)==44:
 phase_end=len(order)*3
 for old,new in [('t<180','t<'+str(phase_end)),('idx>=30','idx>='+str(len(order)//2)),('t<204','t<'+str(phase_end+24)),('(t-180)','(t-'+str(phase_end)+')'),('t==204','t=='+str(phase_end+24)),('t>205','t>'+str(phase_end+25)),('t==530','t=='+str(phase_end+845))]:
  assert old in qa
  qa=qa.replace(old,new)
if tag!='ThreeCitiesA':
 from trial_end import extra
 extension,qa=extra(qa,wrap)
defs=log+extension+wrap('StreetTrial',qa)+wrap('StreetTrialStart','\n'.join(cfg)+'''
call FogEnable(false)
call FogMaskEnable(false)
call SuspendTimeOfDay(true)
call SetFloatGameState(GAME_STATE_TIME_OF_DAY,12.)
call SetGameSpeed(MAP_SPEED_FASTEST)
call STLog("boot","District assignments")
call TimerStart(CreateTimer(),.70,true,function StreetTrial)''')
if len(officers)==44:
 defs=defs.replace('CreateTimer(),.70,true,function StreetTrial','CreateTimer(),.27,true,function StreetTrial')
s=s.replace('function main takes',defs+'function main takes').replace('    call RunInitializationTriggers(  )','    call RunInitializationTriggers(  )\n    call TimerStart(CreateTimer(),5.,false,function StreetTrialStart)')
p=work/(tag+'.j');p.write_bytes(enc(s));compilej(p);mp=root/('NewWorldQA-'+tag+'.w3x');shutil.copyfile(candidate,mp);h=opened(mp,False);assert add(h,str(p),b'war3map.j',0x80000200,2,2);cl(h)

