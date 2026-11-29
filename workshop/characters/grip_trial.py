from grip_pack import *
from math import ceil
tag=sys.argv[1];selected=sys.argv[2:] or list(roster)
seedgame=release if release.is_file() and tag!='GripBench' else stage(selected,G/'bench.tmp')
script=(G/'war3map.j').read_text(encoding='utf8');lines=[]
def view(raw):
 rig,gear=roster[raw];native=db[rig];md=dict(chunks((models/(raw+'.mdx')).read_bytes()));ge=list(entries(md[b'GEOS']));body=[]
 for gg,rec in zip(native['geo'],ge):
  if gg['lod'] or any(k in gg['name'].split(':')[-1].lower() for k in ('organs','skeleton_geo','corpse','death_geo')):continue
  ff=part(rec,b'PVTX','<u2',1).ravel()
  if len(ff)>3:body.append(part(rec,b'VRTX','<f4',3)[np.unique(ff)])
 vv=np.vstack(body);sc=scale(raw) if raw in profiles else PAT[raw][5] if raw in PAT else 1.12
 return round(np.clip((vv[:,2].max()-vv[:,2].min())*sc*3.45,270,790)),round(np.clip(np.percentile(vv[:,2],72)*sc,25,150))
for n,raw in enumerate(selected):
 dst,zoff=view(raw)
 if tag=='GripFinalDetail' and raw=='U000':dst,zoff=485,123
 for k,val in enumerate((repr(raw),dst,zoff)):lines.append(f'call SaveInteger(udg_NzLedger,{-22700-k},{n},{val})')
reg=''.join(jf('GripReg'+str(n),'nothing','\n'.join(lines[n*100:(n+1)*100])) for n in range(ceil(len(lines)/100)))
log=jf('GripRecord','string k,string v','call PreloadGenClear()\ncall PreloadGenStart()\ncall Preload(v)\ncall PreloadGenEnd("NazarickTests\\\\'+tag+'_"+k+".txt")')
run=r'''local integer tick=LoadInteger(udg_NzLedger,-22705,0)
local integer n=tick/20
local integer phase=ModuloInteger(tick,20)
local integer raw=LoadInteger(udg_NzLedger,-22700,n)
local unit u=LoadUnitHandle(udg_NzLedger,-22705,1)
local real x=17300.
local real y=-12200.
local real dist=I2R(LoadInteger(udg_NzLedger,-22701,n))
local real lift=I2R(LoadInteger(udg_NzLedger,-22702,n))
call SaveInteger(udg_NzLedger,-22705,0,tick+1)
if n>=COUNT then
    if n==COUNT and phase==0 then
        call VaultEnter()
        call HouseShow(1)
        call BlzFrameClick(VaultFrame(77))
        return
    elseif n==COUNT and phase==8 then
        call GripRecord("zoom",BlzFrameGetText(VaultFrame(77))+" / "+R2S(GetCameraField(CAMERA_FIELD_TARGET_DISTANCE)))
        call BlzFrameClick(VaultFrame(77))
        return
    elseif n==COUNT and phase==14 then
        call GripRecord("full",BlzFrameGetText(VaultFrame(77))+" / "+R2S(GetCameraField(CAMERA_FIELD_TARGET_DISTANCE)))
        call HouseDismiss()
        return
    elseif n==COUNT and phase<19 then
        return
    endif
    call GripRecord("done",I2S(n)+" inspected")
    call PauseTimer(GetExpiredTimer())
    return
endif
if phase==0 then
    if u!=null then
        call RemoveUnit(u)
    endif
    set u=CreateUnit(Player(5),raw,x,y,260.)
    call SaveUnitHandle(udg_NzLedger,-22705,1,u)
    call SetUnitPathing(u,false)
    call SetUnitInvulnerable(u,true)
    call SetUnitAcquireRange(u,0.)
    call IssueImmediateOrder(u,"holdposition")
    call SetUnitX(u,x)
    call SetUnitY(u,y)
    call ClearSelection()
    call ClearTextMessages()
    call SetUnitAnimationByIndex(u,0)
elseif phase==2 then
    call GripRecord("frame",I2S(n*3)+"_stand")
elseif phase==3 then
    call BlzSetUnitFacingEx(u,322.)
    call SetUnitAnimationByIndex(u,2)
elseif phase==5 then
    call SetUnitTimeScale(u,0.)
    call GripRecord("frame",I2S(n*3)+"_cast")
elseif phase==6 then
    call SetUnitTimeScale(u,1.)
    call BlzSetUnitFacingEx(u,210.)
    call IssuePointOrder(u,"move",x+130.,y+35.)
elseif phase==8 then
    call GripRecord("walk"+I2S(n),R2S(GetUnitX(u)-x))
    call GripRecord("frame",I2S(n*3+1)+"_stand")
elseif phase==9 then
    call IssueImmediateOrder(u,"stop")
    call SetUnitX(u,x)
    call SetUnitY(u,y)
    call BlzSetUnitFacingEx(u,210.)
    call SetUnitAnimationByIndex(u,17)
elseif phase==11 then
    call SetUnitTimeScale(u,0.)
    call GripRecord("frame",I2S(n*3+1)+"_cast")
elseif phase==12 then
    call SetUnitTimeScale(u,1.)
    call BlzSetUnitFacingEx(u,310.)
    call SetUnitAnimationByIndex(u,18)
elseif phase==14 then
    call SetUnitTimeScale(u,0.)
    call GripRecord("frame",I2S(n*3+2)+"_cast")
elseif phase==15 then
    call SetUnitTimeScale(u,1.)
    call BlzSetUnitFacingEx(u,90.)
    call SetUnitAnimationByIndex(u,0)
elseif phase==17 then
    call GripRecord("frame",I2S(n*3+2)+"_stand")
elseif phase==19 then
    call GripRecord("actor"+I2S(n),I2S(GetUnitTypeId(u))+" / "+I2S(BlzGetUnitSkin(u)))
endif
call SetCameraField(CAMERA_FIELD_ROTATION,90.,0.)
call SetCameraField(CAMERA_FIELD_ANGLE_OF_ATTACK,337.,0.)
call SetCameraField(CAMERA_FIELD_TARGET_DISTANCE,dist,0.)
call SetCameraField(CAMERA_FIELD_ZOFFSET,lift,0.)
call SetCameraPosition(GetUnitX(u),GetUnitY(u))
set u=null'''.replace('COUNT',str(len(selected)))
start='\n'.join(f'call ExecuteFunc("GripReg{n}")' for n in range(ceil(len(lines)/100)))+'''
call SetGameSpeed(MAP_SPEED_NORMAL)
call FogEnable(false)
call FogMaskEnable(false)
call SuspendTimeOfDay(true)
call SetFloatGameState(GAME_STATE_TIME_OF_DAY,12.)
call GripRecord("boot","Starting the hand and weapon fitting room")
call TimerStart(CreateTimer(),.22,true,function GripTest)
'''
if tag=='GripFinalDetail':
 run=run.replace('raw,x,y,260.','raw,x,y,235.').replace('BlzSetUnitFacingEx(u,322.)','BlzSetUnitFacingEx(u,157.)').replace('BlzSetUnitFacingEx(u,310.)','BlzSetUnitFacingEx(u,22.)')
 run=run.replace('call HouseShow(1)','call HouseShow(182)')
 run=run.replace('    elseif n=='+str(len(selected))+' and phase<19 then', '''    elseif n==N and phase==15 then
        call HouseShow(182)
        call BlzFrameClick(VaultFrame(73))
        return
    elseif n==N and phase==16 then
        set u=LoadUnitHandle(udg_NzLedger,-21700,0)
        call GripRecord("oldAinz",I2S(BlzGetUnitSkin(u)))
        call BlzFrameClick(VaultFrame(73))
        return
    elseif n==N and phase==17 then
        set u=LoadUnitHandle(udg_NzLedger,-21700,0)
        call GripRecord("newAinz",I2S(BlzGetUnitSkin(u)))
        call BlzFrameClick(VaultFrame(66))
        return
    elseif n==N and phase==18 then
        set u=LoadUnitHandle(udg_NzLedger,-21700,0)
        call GripRecord("maid",I2S(GetUnitTypeId(u)))
        call HouseDismiss()
        return
    elseif n==N and phase<19 then'''.replace('n==N','n=='+str(len(selected))))
script=script.replace('function main takes',reg+log+jf('GripTest','nothing',run)+jf('GripStart','nothing',start)+'function main takes').replace('    call RunInitializationTriggers(  )','    call RunInitializationTriggers(  )\n    call TimerStart(CreateTimer(),4.5,false,function GripStart)')
p=G/(tag+'.j');p.write_bytes(enc(script));compilej(p);temp=root/('NewWorldQA-'+tag+'.w3x');shutil.copyfile(seedgame,temp);h=opened(temp,False)
try:assert add(h,str(p),b'war3map.j',0x80000200,2,2)
finally:cl(h)
(G/(tag+'.order')).write_text('\n'.join(selected))

