from base_fw import *
p=base/'signals_fw.py';s=p.read_text(encoding='utf8')
old=' beam((x,y,z0),(x-49,y,z0),2.4,9 if k>=3 else 11)'
new=''' if k==1:
  # The disk and its suspension beam occupy the whole first bay. Hang the pennant on a separate high arm.
  beam((x,y,100),(x,y,170),3.8,2);beam((x,y,129),(x-22,y,160),2.4,11)
  R(x,y,165,6,2,13,1,8);z0=163
 beam((x,y,z0),(x-49,y,z0),2.4,9 if k>=3 else 11)'''
assert s.count(old)==1;s=s.replace(old,new);p.write_text(s,encoding='utf8')
oldfile=art/'ChallengeGong.mdx';shutil.copyfile(oldfile,base/'first-gong.mdx')
from signals_fw import make,architecture
architecture.D=base;make(1,'ChallengeGong')
subprocess.run(['node',str(base/'convert.cjs')],check=True)
assert sha(oldfile)!=sha(base/'first-gong.mdx');h=opened(candidate,False)
try:assert add(h,str(oldfile),b'Townscape\\ChallengeGong.mdx',0x80000200,2,2)
finally:cl(h)
tag='FieldGong';s=(stage/'war3map.j').read_text(encoding='utf8')
test=r'''function GongLog takes string k,string v returns nothing
call PreloadGenClear()
call PreloadGenStart()
call Preload(v)
call PreloadGenEnd("NazarickTests\\FieldGong_"+k+".txt")
endfunction
function GongTrial takes nothing returns nothing
local integer t=LoadInteger(udg_NzLedger,-24551,0)
local integer phase=ModuloInteger(t,8)
local integer st=t/8
local unit u=LoadUnitHandle(udg_NzLedger,-23431,75)
local real x=GetUnitX(u)
local real y=GetUnitY(u)
local group g
local unit actor
call SaveInteger(udg_NzLedger,-24551,0,t+1)
if st>=4 then
  call GongLog("done",I2S(GetUnitTypeId(u)))
  call PauseTimer(GetExpiredTimer())
else
  if t==0 then
    set g=CreateGroup()
    call GroupEnumUnitsInRange(g,x,y,650.,null)
    loop
      set actor=FirstOfGroup(g)
      exitwhen actor==null
      call GroupRemoveUnit(g,actor)
      if actor!=u and not IsUnitType(actor,UNIT_TYPE_STRUCTURE) then
        call ShowUnit(actor,false)
      endif
    endloop
    call DestroyGroup(g)
  endif
  call ClearTextMessages()
  if phase==0 then
    call FWSignal(-23431,st)
  elseif phase==4 then
    call GongLog("frame",I2S(st)+"_stand")
  endif
  call SetCameraField(CAMERA_FIELD_ROTATION,90.,0.)
  call SetCameraField(CAMERA_FIELD_ANGLE_OF_ATTACK,334.,0.)
  call SetCameraField(CAMERA_FIELD_TARGET_DISTANCE,590.,0.)
  call SetCameraField(CAMERA_FIELD_ZOFFSET,120.,0.)
  call SetCameraPosition(x,y)
endif
set g=null
set actor=null
set u=null
endfunction
function GongStart takes nothing returns nothing
call FogEnable(false)
call FogMaskEnable(false)
call SuspendTimeOfDay(true)
call SetFloatGameState(GAME_STATE_TIME_OF_DAY,12.)
call GongLog("boot","Eastern ridge")
call TimerStart(CreateTimer(),.37,true,function GongTrial)
endfunction
'''
s=s.replace('function main takes',test+'function main takes').replace('    call RunInitializationTriggers(  )','    call RunInitializationTriggers(  )\n    call TimerStart(CreateTimer(),5.,false,function GongStart)')
jp=base/(tag+'.j');jp.write_bytes(enc(s));compilej(jp)
qa=root/('NewWorldQA-'+tag+'.w3x');shutil.copyfile(candidate,qa);h=opened(qa,False);assert add(h,str(jp),b'war3map.j',0x80000200,2,2);cl(h)

