from house_archive import *
tag=sys.argv[1];selected=sys.argv[2:] or ['N000']+list(PAT);prime();s=(H/'candidate.j').read_text(encoding='utf8')
log=jf('HouseEvidence','string k,string v','call PreloadGenClear()\ncall PreloadGenStart()\ncall Preload(v)\ncall PreloadGenEnd("NazarickTests\\\\'+tag+'_"+k+".txt")')
reg=[]
for k,raw in enumerate(selected):
 fn=s[s.index('function CompanyArt'+str(next(v['index'] for v in rows if v['raw']==raw))+' takes'):];id=re.search(r"if id=='(R[wv]..)' then",fn)[1];reg+=["call SaveInteger(udg_NzLedger,-21800,"+str(k)+",'"+raw+"')","call SaveInteger(udg_NzLedger,-21801,"+str(k)+",'"+id+"')"]
body=r'''local integer tick=LoadInteger(udg_NzLedger,-21802,0)
local integer n=tick/30
local integer phase=ModuloInteger(tick,30)
local integer raw=LoadInteger(udg_NzLedger,-21800,n)
local integer skill=LoadInteger(udg_NzLedger,-21801,n)
local unit u=LoadUnitHandle(udg_NzLedger,-21802,1)
local unit v=LoadUnitHandle(udg_NzLedger,-21802,2)
local real x=17300.
local real y=-12200.
local integer plate=n*2
local string id=I2S(n)
call SaveInteger(udg_NzLedger,-21802,0,tick+1)
if tick==0 then
    call VaultEnter()
    call VaultOpen(1)
    call HouseShow(2)
    call HouseButton(67)
    call HouseButton(69)
    call HouseButton(71)
    call HouseButton(72)
    call HouseButton(73)
    call HouseEvidence("gallery",I2S(BlzGetUnitSkin(LoadUnitHandle(udg_NzLedger,-21700,0)))+" / "+I2S(LoadInteger(udg_NzLedger,-21703,2))+" / "+I2S(LoadInteger(udg_NzLedger,-21700,3))+" / "+I2S(IntegerTertiaryOp(BlzFrameIsVisible(VaultFrame(65)),1,0)))
    call HouseButton(74)
    call HouseButton(73)
    call HouseButton(74)
    call HouseButton(66)
    call HouseEvidence("next",I2S(GetUnitTypeId(LoadUnitHandle(udg_NzLedger,-21700,0))))
    call HouseButton(75)
    call VaultReturn()
    call HouseEvidence("cleanup",I2S(IntegerTertiaryOp(LoadUnitHandle(udg_NzLedger,-21700,0)==null and not BlzFrameIsVisible(VaultFrame(65)),1,0)))

    REG
    set raw=LoadInteger(udg_NzLedger,-21800,0)
    set skill=LoadInteger(udg_NzLedger,-21801,0)
    call FogEnable(false)
    call FogMaskEnable(false)
    call SuspendTimeOfDay(true)
    call SetFloatGameState(GAME_STATE_TIME_OF_DAY,12.)
    call HouseEvidence("boot","Roster checks started")
endif
if n>=COUNT then
    if phase==0 then
        call VaultEnter()
        call HouseShow(2)
        return
    elseif phase==5 then
        call HouseEvidence("frame","90_stand")
        return
    elseif phase<9 then
        return
    endif
    call HouseButton(75)
    call VaultReturn()
    call HouseEvidence("done",I2S(n)+" individually exercised")
    call PauseTimer(GetExpiredTimer())
    return
endif
if phase==0 then
    if u!=null then
        call RemoveUnit(u)
    endif
    if v!=null then
        call RemoveUnit(v)
    endif
    set u=CreateUnit(Player(5),raw,x,y,269.)
    set v=CreateUnit(Player(PLAYER_NEUTRAL_AGGRESSIVE),'hfoo',x+470.,y-30.,180.)
    call PauseUnit(v,true)
    call BlzSetUnitMaxHP(v,125000)
    call SetWidgetLife(v,125000.)
    call SetUnitPathing(u,false)
    call SetUnitInvulnerable(u,true)
    call SetUnitX(u,x)
    call SetUnitY(u,y)
    call SaveUnitHandle(udg_NzLedger,-21802,1,u)
    call SaveUnitHandle(udg_NzLedger,-21802,2,v)
    call ClearSelection()
    call ClearTextMessages()
    call SetUnitAnimationByIndex(u,0)
    call IssueImmediateOrder(u,"holdposition")
    call BlzSetUnitFacingEx(u,259.)
elseif phase==4 then
    call HouseEvidence("frame",I2S(plate)+"_stand")
elseif phase==7 then
    call IssuePointOrder(u,"move",x+173.,y+16.)
elseif phase==10 then
    call HouseEvidence("walk"+id,R2S(GetUnitX(u)-x))
    call HouseEvidence("frame",I2S(plate+1)+"_stand")
elseif phase==13 then
    call IssueImmediateOrder(u,"stop")
    call SetUnitX(u,x)
    call SetUnitY(u,y)
    call BlzSetUnitFacingEx(u,328.)
    call SetUnitAnimationByIndex(u,2)
elseif phase==15 then
    call HouseEvidence("frame",I2S(plate+1)+"_cast")
elseif phase==18 then
    call IssueImmediateOrder(u,"holdposition")
    call BlzSetUnitFacingEx(u,254.)
    call CompanyCast(u,v,skill,GetUnitX(v),GetUnitY(v))
    call HouseEvidence("actor"+id,I2S(GetUnitTypeId(u))+" / "+I2S(raw)+" / "+I2S(GetUnitAbilityLevel(u,skill))+" / "+I2S(IntegerTertiaryOp(LoadReal(udg_NzLedger,GetHandleId(u),skill)>NzClock(),1,0)))
elseif phase==20 then
    call HouseEvidence("frame",I2S(plate)+"_cast")
elseif phase==24 then
    call SetUnitAnimationByIndex(u,18)
endif
call SetCameraField(CAMERA_FIELD_ROTATION,90.,0.)
call SetCameraField(CAMERA_FIELD_ANGLE_OF_ATTACK,338.,0.)
call SetCameraField(CAMERA_FIELD_TARGET_DISTANCE,VIEWRANGE,0.)
call SetCameraField(CAMERA_FIELD_ZOFFSET,61.+IntegerTertiaryOp(raw=='NZ02',145,IntegerTertiaryOp(raw=='NZ09',95,0)),0.)
call SetCameraPosition(GetUnitX(u),GetUnitY(u))
set u=null
set v=null'''.replace('REG','\n'.join(reg)).replace('COUNT',str(len(selected))).replace('VIEWRANGE','(540.+IntegerTertiaryOp(raw==\'NZ02\',1030,IntegerTertiaryOp(raw==\'NZ09\',670,IntegerTertiaryOp(raw==\'N001\',160,0))))')
fn=log+jf('HouseCheck','nothing',body)+jf('HouseStart','nothing','call TimerStart(CreateTimer(),.24,true,function HouseCheck)')
s=s.replace('function main takes',fn+'function main takes').replace('    call RunInitializationTriggers(  )','    call RunInitializationTriggers(  )\n    call TimerStart(CreateTimer(),3.,false,function HouseStart)')
p=H/(tag+'.j');p.write_bytes(enc(s));compilej(p)
target=root/('NewWorldQA-'+tag+'.w3x');shutil.copyfile(H/'candidate.tmp',target);h=opened(target,False)
try:assert add(h,str(p),b'war3map.j',0x80000200,2,2)
finally:cl(h)


