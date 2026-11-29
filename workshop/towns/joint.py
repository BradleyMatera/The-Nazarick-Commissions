from common import *
tag=sys.argv[1]
# First run the story inside the final archive, then hand the running client to the original dispatch suite.
fn=jf('STCampaign','nothing',r'''local integer t=LoadInteger(udg_NzLedger,-12770,0)+1
local integer ep=LoadInteger(udg_NzLedger,-12770,1)
local integer step=LoadInteger(udg_NzLedger,-12770,2)
local integer j=1
local unit king=gg_unit_U000_0163
local unit u
local unit v
local real hp
call SaveInteger(udg_NzLedger,-12770,0,t)
if t==1 then
    call CMLog("boot","Combined release test entered")
    call AtlasMenu(8000)
    call AtlasMenu(8100)
    call DialogDisplay(Player(5),LoadDialogHandle(udg_NzLedger,0,30),false)
    call AtlasChat("-episode 1")
    call KillUnit(LoadUnitHandle(udg_NzLedger,-12401,0))
elseif t==4 then
    call CMLog("failure","Active after loss "+I2S(LoadInteger(udg_NzLedger,-12400,0)))
    call AtlasChat("-replay")
    call CMLog("retry","Replay after loss "+I2S(LoadInteger(udg_NzLedger,-12400,0)))
    call SagaReset()
elseif t>5 then
    if step==0 then
        set ep=ep+1
        if ep>12 then
            call AtlasChat("-replay")
            call CMLog("replay","Replayed "+I2S(LoadInteger(udg_NzLedger,-12400,0)))
            call AtlasMenu(8184)
            call CMLog("storyDone",I2S(LoadInteger(udg_NzLedger,-12770,9))+"/12 rulings; active "+I2S(LoadInteger(udg_NzLedger,-12400,0))+"; final post "+I2S(GetHandleId(LoadUnitHandle(udg_NzLedger,-12402,12))))
            call NzGate(king,5330.5,1907.7,true)
            call TimerStart(CreateTimer(),1.,true,function CMRun)
            call PauseTimer(GetExpiredTimer())
            return
        endif
        call SaveInteger(udg_NzLedger,-12770,1,ep)
        call SaveInteger(udg_NzLedger,-12770,2,1)
        call SaveInteger(udg_NzLedger,-12770,3,t)
        call AtlasChat("-next")
        if LoadInteger(udg_NzLedger,-12400,0)!=ep then
            call AtlasChat("-episode "+I2S(ep))
        endif
    else
        loop
            exitwhen j>8
            set u=LoadUnitHandle(udg_NzLedger,-12401,j)
            if j!=6 and GetWidgetLife(u)>.405 then
                call UnitDamageTarget(king,u,999999.,false,false,ATTACK_TYPE_CHAOS,DAMAGE_TYPE_UNIVERSAL,null)
            endif
            set j=j+1
        endloop
        set v=LoadUnitHandle(udg_NzLedger,-12401,6)
        if v!=null and not IsUnitInRange(king,v,180.) then
            call IssuePointOrder(king,"move",GetUnitX(v),GetUnitY(v))
        endif
        if LoadBoolean(udg_NzLedger,-12401,40) or t>LoadInteger(udg_NzLedger,-12770,3)+55 then
            set u=LoadUnitHandle(udg_NzLedger,-12401,0)
            call CMLog("scene"+I2S(ep),"Current "+I2S(LoadInteger(udg_NzLedger,-12400,0))+" alive "+R2S(GetWidgetLife(u))+" act2 "+I2S(IntegerTertiaryOp(LoadBoolean(udg_NzLedger,-12401,43),1,0))+" escort "+I2S(IntegerTertiaryOp(LoadBoolean(udg_NzLedger,-12401,44),1,0))+" guest at "+R2S(GetUnitX(u))+","+R2S(GetUnitY(u))+" Ainz "+R2S(GetUnitX(king))+","+R2S(GetUnitY(king))+" target "+R2S(GetUnitX(v))+","+R2S(GetUnitY(v)))
            call AtlasMenu(8171+ModuloInteger(ep,2))
            if LoadInteger(udg_NzLedger,-12403,ep)>0 then
                call SaveInteger(udg_NzLedger,-12770,9,1+LoadInteger(udg_NzLedger,-12770,9))
            endif
            call SaveInteger(udg_NzLedger,-12770,2,0)
        endif
    endif
endif
set u=null
set v=null
set king=null''')
s=(root/'council/qa.j').read_text();s=s.replace('function main takes',fn+'function main takes')
origin='    call TimerStart(CreateTimer(),1.,true,function CMRun)'
idx=s.rindex(origin);s=s[:idx]+s[idx:].replace(origin,'    call TimerStart(CreateTimer(),.8,true,function STCampaign)',1)
p=D/'joint.j';p.write_bytes(enc(s));compilej(p);target=root/('NewWorldQA-'+tag+'.w3x');shutil.copyfile(D/'install.tmp',target);h=opened(target,False);assert add(h,str(p),b'war3map.j',0x80000200,2,2);assert cl(h)

