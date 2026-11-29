from mpq import *
import time
suf='1127E'
srcmap=root/'Sovereign.w3x'
script=(root/'mod/war3map.j').read_text(encoding='utf8')
# Instrument a separate disposable test archive. Production contains no diagnostics.
def qa(t):
 return '''
function NzQAFlush takes string message returns nothing
    call PreloadGenClear()
    call PreloadGenStart()
    call Preload(message)
    call PreloadGenEnd("Sovereign_QA_'''+suf+'''.txt")
    call DisplayTimedTextToPlayer(GetLocalPlayer(),0,0,240,message)
endfunction
function NzQA takes nothing returns nothing
    local integer phase=LoadInteger(udg_NzLedger,0,90)
    local unit c=gg_unit_U000_0163
    local unit u
    local integer i=0
    local boolean ok=true
    local integer failed=LoadInteger(udg_NzLedger,0,91)
    local real x=GetUnitX(c)
    local real y=GetUnitY(c)
    if phase==0 then
        call SaveStr(udg_NzLedger,0,95,"init "+I2S(GetUnitAbilityLevel(c,'Az00'))+" gate "+I2S(GetUnitAbilityLevel(c,'AzGT'))+" name "+GetObjectName('Az00')+" maid "+GetUnitName(LoadUnitHandle(udg_NzLedger,4,9)))
        set ok=GetUnitAbilityLevel(c,'Az00')==1 and GetUnitTypeId(LoadUnitHandle(udg_NzLedger,4,9))=='EM00'
        call NzQAFlush("Boot: "+I2S(GetHandleId(c)))
        loop
            exitwhen i>=10
            call NzPage(i)
            if GetUnitAbilityLevel(c,NzRaw(i*4+3))!=1 then
                set ok=false
            endif
            set i=i+1
        endloop
        call NzPage(0)
        call NzMuster()
        call NzLegion(0)
        set ok=ok and GetUnitTypeId(LoadUnitHandle(udg_NzLedger,4,15))=='NZ01'
        call NzOpinion(3,75)
        set ok=ok and NzMood(3)=="mobilized"
        call NzOpinion(3,-100)
        set ok=ok and NzMood(3)=="welcoming"
        call SetUnitPosition(c,21900,-6500)
        call SetUnitOwner(c,Player(5),true)
        call BlzSetUnitWeaponBooleanField(c,UNIT_WEAPON_BF_ATTACKS_ENABLED,0,false)
        set u=CreateUnit(Player(PLAYER_NEUTRAL_AGGRESSIVE),'nban',GetUnitX(c)+260,GetUnitY(c),90)
        call BlzSetUnitMaxHP(u,30000)
        call SetWidgetLife(u,30000)
        call SaveUnitHandle(udg_NzLedger,0,93,u)
        call SetUnitInvulnerable(c,true)
        set ok=IssueTargetOrder(c,"acidbomb",u) and ok
    elseif phase==1 then
        set u=LoadUnitHandle(udg_NzLedger,0,93)
        set ok=GetWidgetLife(u)<=.405 and LoadReal(udg_NzLedger,5,'Az00')>0
        call NzPage(2)
        set ok=IssuePointOrder(c,"flamestrike",GetUnitX(c)+375,GetUnitY(c)) and ok
    elseif phase==2 then
        set ok=LoadReal(udg_NzLedger,5,'Az20')>0 and LoadInteger(udg_NzLedger,53,0)>0
        call NzPage(3)
        set u=CreateUnit(Player(PLAYER_NEUTRAL_AGGRESSIVE),'hkni',x+330,y,180)
        call SaveUnitHandle(udg_NzLedger,0,93,u)
        call BlzSetUnitMaxHP(u,50000)
        call SetWidgetLife(u,50000)
        set ok=IssueImmediateOrder(c,"thunderclap") and ok
    elseif phase==3 then
        set u=LoadUnitHandle(udg_NzLedger,0,93)
        set ok=LoadReal(udg_NzLedger,GetHandleId(u),1)>NzClock()
        call NzPage(0)
        set ok=IssueTargetOrder(c,"doom",u) and ok
    elseif phase==4 then
        set u=LoadUnitHandle(udg_NzLedger,0,93)
        set ok=GetWidgetLife(u)<=.405 or LoadBoolean(udg_NzLedger,GetHandleId(u),4)
    elseif phase==5 then
        set u=LoadUnitHandle(udg_NzLedger,0,93)
        set ok=GetWidgetLife(u)<=.405
        call NzGate(c,-4300,21400,true)
        set ok=ok and NzRegion(GetUnitX(c),GetUnitY(c))==2
    else
        call NzQAFlush("FINAL bitmask "+I2S(failed)+" "+LoadStr(udg_NzLedger,0,95))
        call SaveGame("SovereignQA_'''+suf+'''_"+I2S(failed)+".w3z")
        call PauseTimer(GetExpiredTimer())
        return
    endif
    if not ok then
        set failed=failed+R2I(Pow(2.,phase))
    endif
    call SaveStr(udg_NzLedger,0,95,LoadStr(udg_NzLedger,0,95)+" |p"+I2S(phase)+" order "+I2S(GetUnitCurrentOrder(c))+" spell "+I2S(GetUnitAbilityLevel(c,NzRaw((LoadInteger(udg_NzLedger,0,21)-1)*4)))+" lastCD "+I2S(R2I(LoadReal(udg_NzLedger,5,'Az00'))))
    call NzQAFlush("phase "+I2S(phase)+" failure bitmask "+I2S(failed)+" "+LoadStr(udg_NzLedger,0,95))
    call SaveInteger(udg_NzLedger,0,90,phase+1)
    call SaveInteger(udg_NzLedger,0,91,failed)
endfunction
'''
script=script.replace('function main takes',qa(suf)+'\nfunction main takes').replace('    call RunInitializationTriggers(  )','    call RunInitializationTriggers(  )\n    call TimerStart(CreateTimer(),2.5,true,function NzQA)')
p=root/'qa.j';p.write_text(script,encoding='utf8');test=root/('SovereignQA_'+suf+'.w3x');shutil.copyfile(srcmap,test)
h=opened(test,False);assert add(h,str(p),b'war3map.j',0x80000200,2,2);cl(h)




