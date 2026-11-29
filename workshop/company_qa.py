from company_build import *
from depthdata import lookup
import sys
tag=sys.argv[1];s=(outdir/'war3map.j').read_text()
fns=lookup('CQtype',["'"+k['raw']+"'" for k in kits],'integer')
for slot in range(8):
 fns+=lookup('CQid'+str(slot),["'"+spellid(j,slot)+"'" for j in range(44)],'integer')
 fns+=lookup('CQshape'+str(slot),[str('stap'.index(row['moves'][slot][1])) for row in kits],'integer')
 fns+=lookup('CQorder'+str(slot),[q(orderlist[row['moves'][slot][1]][slot%4]) for row in kits],'string')
fns+=jf('CQlog','string kind, string msg',r'''call PreloadGenClear()
call PreloadGenStart()
call Preload(msg)
call PreloadGenEnd("NazarickTests\\TAG_"+kind+".txt")'''.replace('TAG',tag))
fns+=jf('CQrun','nothing','''local integer tick=LoadInteger(udg_NzLedger,-8400,0)
local integer i
local integer j
local integer page
local boolean accepted
local integer stage
local integer batch
local integer id
local integer shape
local integer sk
local integer testCount
local unit c
local unit target
local unit ally
local real x
local real y=28240.
local string ord
local string miss=LoadStr(udg_NzLedger,-8400,2)
call SaveInteger(udg_NzLedger,-8400,0,tick+1)
if tick==0 then
call CQlog("boot","Started")
call DepthTravel(3)
endif
set batch=tick/6
set page=batch/11
set stage=ModuloInteger(tick,6)
if batch>=22 then
call CQlog("final","Engine casts "+I2S(LoadInteger(udg_NzLedger,-8400,1))+"/352. Failures "+miss)
call PauseTimer(GetExpiredTimer())
return
endif
if stage>=2 and stage<=5 then
set sk=0
set i=0
loop
exitwhen i>=4
if not LoadBoolean(udg_NzLedger,-8404,(ModuloInteger(batch,11)*4+i)*8+page*4+stage-2) then
set sk=sk+1
endif
set i=i+1
endloop
if sk>0 and LoadInteger(udg_NzLedger,-8407,tick)<2 then
call SaveInteger(udg_NzLedger,-8407,tick,1+LoadInteger(udg_NzLedger,-8407,tick))
call SaveInteger(udg_NzLedger,-8400,0,tick)
set stage=stage-1
endif
endif
set i=0
loop
exitwhen i>=4
set j=ModuloInteger(batch,11)*4+i
set x=DepthX(3)-900.+i*560.
if stage==0 then
set c=CreateUnit(Player(5),CQtype(j),x,y,270.)
call BlzSetUnitWeaponBooleanField(c,UNIT_WEAPON_BF_ATTACKS_ENABLED,0,false)
call SetUnitInvulnerable(c,true)
call SetUnitState(c,UNIT_STATE_MANA,GetUnitState(c,UNIT_STATE_MAX_MANA))
set target=CreateUnit(Player(PLAYER_NEUTRAL_AGGRESSIVE),'hkni',x+100,y-100.,90.)
call BlzSetUnitMaxHP(target,300000)
call SetWidgetLife(target,300000.)
call SetUnitMoveSpeed(target,0.)
call BlzSetUnitWeaponBooleanField(target,UNIT_WEAPON_BF_ATTACKS_ENABLED,0,false)
set ally=CreateUnit(Player(5),'hfoo',x-120,y,90.)
call BlzSetUnitWeaponBooleanField(ally,UNIT_WEAPON_BF_ATTACKS_ENABLED,0,false)
call BlzSetUnitMaxHP(ally,20000)
call SetWidgetLife(ally,3900.)
call SaveUnitHandle(udg_NzLedger,-8401,i,c)
call SaveUnitHandle(udg_NzLedger,-8402,i,target)
call SaveUnitHandle(udg_NzLedger,-8403,i,ally)
if GetUnitAbilityLevel(c,CQid0(j))<1 then
set miss=miss+" default"+I2S(j)
endif
call CourtEquip(c,10)
if GetUnitAbilityLevel(c,CQid0(j))>0 or GetUnitAbilityLevel(c,LoadInteger(udg_NzLedger,CQtype(j),40))<1 then
set miss=miss+" folio"+I2S(j)
endif
call CourtEquip(c,11*page)
elseif stage<=4 then
set c=LoadUnitHandle(udg_NzLedger,-8401,i)
set target=LoadUnitHandle(udg_NzLedger,-8402,i)
set ally=LoadUnitHandle(udg_NzLedger,-8403,i)
if page==0 and stage==2 and j==0 and LoadReal(udg_NzLedger,GetHandleId(ally),9)<1000. then
set miss=miss+" intercept"
elseif page==0 and stage==3 and j==5 and not CompanyOffer(c) then
set miss=miss+" blood-offering"
elseif page==0 and stage==3 and j==29 and GetWidgetLife(ally)<4950. then
set miss=miss+" cure"
elseif page==0 and stage==4 and page==0 and j==10 and LoadReal(udg_NzLedger,GetHandleId(c),GetHandleId(target))<=NzClock() then
set miss=miss+" conductor"
endif
call IssueImmediateOrder(c,"stop")
call SetUnitPosition(c,x,y)
call SetUnitPosition(target,x+100,y-100.)
call SetUnitPosition(ally,x-120,y)
SLOTS
if not LoadBoolean(udg_NzLedger,-8404,j*8+page*4+stage-1) then
if GetUnitAbilityLevel(c,id)<1 then
set miss=miss+" missing"+I2S(j)+"/"+I2S(stage)
endif
if shape==0 then
set accepted=IssueImmediateOrder(c,ord)
elseif shape==1 then
set accepted=IssueTargetOrder(c,ord,target)
elseif shape==2 then
set accepted=IssueTargetOrder(c,ord,ally)
else
set accepted=IssuePointOrder(c,ord,x+100.,y-95.)
endif
if not accepted then
call CQlog("rejected",I2S(j)+"/"+I2S(page*4+stage-1)+" "+ord+" unit "+I2S(GetUnitTypeId(c))+" hp "+R2S(GetWidgetLife(c)))
endif
endif
else
set c=LoadUnitHandle(udg_NzLedger,-8401,i)
set target=LoadUnitHandle(udg_NzLedger,-8402,i)
set ally=LoadUnitHandle(udg_NzLedger,-8403,i)
if page==0 and j==14 and GetWidgetLife(c)>.405 then
set miss=miss+" sacrifice"
elseif page==0 and j==10 and LoadReal(udg_NzLedger,GetHandleId(c),GetHandleId(target))>NzClock() then
set miss=miss+" consume-mark"
endif
set sk=0
loop
exitwhen sk==4
if not LoadBoolean(udg_NzLedger,-8404,j*8+page*4+sk) then
set miss=miss+" cast"+I2S(j)+"/"+I2S(page*4+sk)
endif
set sk=sk+1
endloop
call RemoveUnit(c)
call RemoveUnit(target)
call RemoveUnit(ally)
endif
set i=i+1
endloop
if stage==5 then
call CQlog("progress",I2S(batch+1) +"/22 batches. Casts "+I2S(LoadInteger(udg_NzLedger,-8400,1))+" Failures "+miss)
endif
call SaveStr(udg_NzLedger,-8400,2,miss)
set c=null
set target=null
set ally=null'''.replace('SLOTS','\n'.join(('if' if k==0 else 'elseif')+f' stage+page*4=={k+1} then\nset id=CQid{k}(j)\nset shape=CQshape{k}(j)\nset ord=CQorder{k}(j)' for k in range(8))+'\nendif'))
for j in range(44):
 for k in range(8):
  key=f'call SetUnitAnimationByIndex(c,{8+k})'
  anchor=f"id=='{spellid(j,k)}' then\n    "+key
  if anchor not in s:raise ValueError(anchor)
  s=s.replace(anchor,anchor+f'\n    if not LoadBoolean(udg_NzLedger,-8404,{j*8+k}) then\n    call SaveInteger(udg_NzLedger,-8400,1,1+LoadInteger(udg_NzLedger,-8400,1))\n    call SaveBoolean(udg_NzLedger,-8404,{j*8+k},true)\n    endif')
s=s.replace('function main takes',fns+'function main takes').replace('    call RunInitializationTriggers(  )','    call RunInitializationTriggers(  )\n    call TimerStart(CreateTimer(),1.65,true,function CQrun)')
p=folder/'qa.j';p.write_bytes(enc(s));compilej(p);m=root/f'NewWorldQA-{tag}.w3x';shutil.copyfile(folder/'Court of Nazarick.w3x',m);h=opened(m,False);assert add(h,str(p),b'war3map.j',0x80000200,2,2);assert cl(h)

