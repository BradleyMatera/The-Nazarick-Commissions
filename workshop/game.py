from data import *
from pathlib import Path
fx=dict(DEATH=r'Abilities\Spells\Undead\DeathPact\DeathPactTarget.mdl',LIGHT=r'Abilities\Spells\Human\Resurrect\ResurrectTarget.mdl',FIRE=r'Abilities\Spells\Other\Doom\DoomDeath.mdl',ICE=r'Abilities\Spells\Undead\FrostNova\FrostNovaTarget.mdl',STOMP=r'Abilities\Spells\Orc\WarStomp\WarStompCaster.mdl',HOLY=r'Abilities\Spells\Human\HolyBolt\HolyBoltSpecialArt.mdl',BOLT=r'Abilities\Spells\Orc\LightningBolt\LightningBoltMissile.mdl',BLINK=r'Abilities\Spells\NightElf\Blink\BlinkTarget.mdl',DUST=r'Abilities\Spells\Human\Thunderclap\ThunderClapCaster.mdl',HEAL=r'Abilities\Spells\NightElf\Tranquility\TranquilityTarget.mdl')
def q(t):return '"'+t.replace('\\','\\\\').replace('"','\\"')+'"'
def transform(s):
 for k,v in fx.items():s=s.replace('FX_'+k,q(v))
 return s
combat=Path('combat.j').read_text(encoding='utf-8-sig')
beam=r'''function NzBeamEnd takes nothing returns nothing
    local timer t=GetExpiredTimer()
    call DestroyLightning(LoadLightningHandle(udg_NzLedger,GetHandleId(t),0))
    call FlushChildHashtable(udg_NzLedger,GetHandleId(t))
    call DestroyTimer(t)
    set t=null
endfunction
function NzBeam takes unit a, unit b returns nothing
    local timer t=CreateTimer()
    local lightning l=AddLightning("CLPB",true,GetUnitX(a),GetUnitY(a),GetUnitX(b),GetUnitY(b))
    call SaveLightningHandle(udg_NzLedger,GetHandleId(t),0,l)
    call TimerStart(t,.38,false,function NzBeamEnd)
    set t=null
    set l=null
endfunction
'''
combat=combat.replace('function NzFork ',beam+'\nfunction NzFork ').replace('call AddLightningLocTimed is invalid','call NzBeam(last,u)')
def func(name,args,body,ret='nothing'):
 return 'function '+name+' takes '+args+' returns '+ret+'\n'+'\n'.join('    '+s for s in body.splitlines())+'\nendfunction\n\n'
def branch(var,items):
 return '\n'.join(('if ' if i==0 else 'elseif ')+var+'=='+key+' then\n'+'\n'.join('    '+l for l in val.splitlines()) for i,(key,val) in enumerate(items))+'\nendif'
def call(s):return 'call '+s
def area(r,p,m):return f'call NzArea(c,x,y,{r},{p},{m})'
def ring(r,d,col):return f'call NzSeal(x,y,{r},{d},{col})'
def que(r,p,m,e,d,sc=2):return f'call NzQueue(c,null,x,y,{r},{p},{m},FX_{e},{sc},{d})'
def dot(p,e,ds):return '\n'.join(f'call NzQueue(c,u,0,0,0,{p},0,FX_{e},1.4,{d})' for d in ds)
def army(raw,n,r,life):return f"call NzFormation(GetOwningPlayer(c),'{raw}',{n},x,y,{r},{life})"
def block(*l):return '\n'.join(l)
selfxy='set x=GetUnitX(c)\nset y=GetUnitY(c)'
def line(l,r,p,fx):return f'call NzLine(c,x,y,{l},{r},{p},FX_{fx})'
death='call NzDeath(c,u,true)'
glacier=line(840,225,3100,'ICE')
inferno=block(ring(540,2,'255,80,35'),*(que(r,1900,0,'FIRE',d) for r,d in [(250,.3),(390,1),(540,1.8)]))
rslash=line(1100,280,7500,'BLINK')
casts=[
death,block(selfxy,ring(750,.8,'165,60,220'),'call NzDeath(c,null,false)'),death,block('call SaveReal(udg_NzLedger,0,15,NzClock()+15.)','call NzSeal(GetUnitX(c),GetUnitY(c),480,12,215,165,75)','call NzSay("Eclipse is primed. Cast a death spell within 15 seconds to start its twelve-second verdict.")'),
block('call SaveInteger(udg_NzLedger,0,17,3)',rslash),dot(4200,'FIRE',[.05,.55,1.05]),'call NzFork(c,u,8)',block(ring(1250,1,'255,115,45'),que(650,12500,0,'FIRE',.9,4),que(1250,8800,0,'STOMP',1.55,5)),
block(ring(950,2.2,'255,220,120'),que(950,28000,0,'LIGHT',2,5),'set i=0','loop','    exitwhen i>=8','    call NzQueue(c,null,x+620*Cos(i*bj_PI/4),y+620*Sin(i*bj_PI/4),0,0,0,FX_HOLY,2.8,2.03+i*.035)','    set i=i+1','endloop'),
block(ring(1800,1.6,'165,25,75'),'set i=NzArea(c,x,y,1800,0,6)','if i>0 then',"    call NzFormation(GetOwningPlayer(c),'nzD8',IMinBJ(5,1+(i-1)/8),x,y,300,0)",'endif','call NzSay("Sacrifices claimed: "+I2S(i))'),
block(ring(900,5,'110,210,255'),*(que(900,2.15,2,'ICE',t,3) for t in [.05,2.05,4.05])),army('nzD9',6,220,45),
block(selfxy,ring(1400,1.4,'170,185,240'),area(1400,6,2)),'call NzGate(c,x,y,false)','call NzGate(c,x,y,true)',block(ring(700,2.2,'135,60,215'),*(que(r,p,m,'DEATH',d) for r,p,m,d in [(700,1800,3,.12),(580,2600,3,.75),(480,3200,3,1.4),(430,12500,0,2.1)])),
army('nzD1',1,0,0),block(army('nzD6',1,0,0),army('nzD2',2,110,0)),army('nzD7',1,0,60),block(selfxy,ring(750,.8,'165,85,205'),area(750,4500,8)),
dot(1400,'HOLY',[.05,.2,.36]),block('call NzBeam(c,u)','call NzStrike(c,u,5200)','call NzArea(c,GetUnitX(u),GetUnitY(u),300,1900,0)'),block(ring(650,.85,'130,95,185'),que(650,6800,3,'STOMP',.7)),block(ring(450,1.5,'100,175,255'),*(que(450,3500,0,'BOLT',d) for d in [.1,.6,1.1])),
block("call BlzSetUnitSkin(c,'nbld')",'call BlzSetUnitBaseDamage(c,BlzGetUnitBaseDamage(c,0)+3200,0)','call SaveBoolean(udg_NzLedger,0,20,true)','call TimerStart(CreateTimer(),20,false,function NzWarriorEnd)'),
block('call SaveReal(udg_NzLedger,GetHandleId(c),11,NzClock()+18)','call NzFx(FX_LIGHT,GetUnitX(c),GetUnitY(c),1.4)'),block('call SaveReal(udg_NzLedger,GetHandleId(c),12,NzClock()+15)','call NzFx(FX_STOMP,GetUnitX(c),GetUnitY(c),1.2)'),
'call NzSay(GetUnitName(u)+"  |  HP "+I2S(R2I(GetWidgetLife(u)))+" / "+I2S(BlzGetUnitMaxHP(u))+"  |  MP "+I2S(R2I(GetUnitState(u,UNIT_STATE_MANA)))+" / "+I2S(BlzGetUnitMaxMana(u)))',
block('if IsUnitAlly(u,GetOwningPlayer(c)) and (IsUnitType(u,UNIT_TYPE_UNDEAD) or u==c) then','    call SetWidgetLife(u,GetWidgetLife(u)+12000)','    call NzFx(FX_DEATH,GetUnitX(u),GetUnitY(u),1.4)','endif'),army('nzDA',1,0,45),line(1050,360,4300,'DUST'),
block('set a=Atan2(y-GetUnitY(c),x-GetUnitX(c))','set i=-3','loop','    exitwhen i>3',"    call NzRaise(GetOwningPlayer(c),'nzDB',x+130*Cos(a+i*.42)-85*i*Sin(a),y+130*Sin(a+i*.42)+85*i*Cos(a),24)",'    set i=i+1','endloop')]
guards=[block(selfxy,ring(540,1,'215,175,90'),area(540,2400,7)),army('nzDF',2,100,35),block(ring(540,2.2,'90,225,125'),que(540,2200,1,'HEAL',.1),que(540,2200,1,'HEAL',2)),block('call SaveInteger(udg_NzLedger,0,17,1)',glacier),block('call SaveInteger(udg_NzLedger,0,17,2)',inferno),block('if not IsTerrainPathable(x,y,PATHING_TYPE_WALKABILITY) then','    call SetUnitPosition(c,x,y)','endif',selfxy,'call NzFx(FX_DEATH,x,y,1.8)',area(390,3100,4)),line(570,210,2800,'STOMP'),block('if LoadInteger(udg_NzLedger,0,17)==2 then',inferno,'elseif LoadInteger(udg_NzLedger,0,17)==3 then',rslash,'else',glacier,'endif')]
maidacts=[block(selfxy,'call NzFx(FX_STOMP,x,y,1.6)',area(320,2500,0)),que(480,3200,1,'HEAL',.1),dot(2100,'BOLT',[.05,.42]),dot(4800,'DUST',[.12]),dot(1000,'DEATH',[.05,1,2]),army('ucs1',3,110,25)]
def lookup(name,args,ret,var,items,default):return func(name,args,branch(var,[(k,'return '+v) for k,v in items])+'\nreturn '+default,ret)
code=transform(combat)+'\n'
code+=lookup('NzRaw','integer i','integer','i',[(str(i),"'"+c+"'") for i,c in enumerate(codes)],'0')
code+=lookup('NzCooldown','integer id','real','id',[("'"+c+"'",str(v)+'.') for c,v in cool.items()],'0.')
code+=func('NzPage','integer page',r'''local unit c=gg_unit_U000_0163
local integer old=LoadInteger(udg_NzLedger,0,21)-1
local integer i=0
local integer id
local real remains
if old==page then
    return
endif
loop
    exitwhen i>=4
    if old>=0 then
        call UnitRemoveAbility(c,NzRaw(old*4+i))
    endif
    set id=NzRaw(page*4+i)
    call UnitAddAbility(c,id)
    set remains=LoadReal(udg_NzLedger,5,id)-NzClock()
    if remains>0 then
        call BlzStartUnitAbilityCooldown(c,id,remains)
    endif
    set i=i+1
endloop
call SaveInteger(udg_NzLedger,0,21,page+1)
set c=null''')
flightend=r'''function NzFlightEnd takes nothing returns nothing
    local timer t=GetExpiredTimer()
    local unit c=gg_unit_U000_0163
    if LoadReal(udg_NzLedger,0,24)<=NzClock()+.03 then
        call BlzSetUnitIntegerField(c,UNIT_IF_MOVE_TYPE,1)
        call SetUnitPathing(c,true)
        call SetUnitFlyHeight(c,0,600)
        if IsTerrainPathable(GetUnitX(c),GetUnitY(c),PATHING_TYPE_WALKABILITY) then
            call SetUnitPosition(c,LoadReal(udg_NzLedger,0,25),LoadReal(udg_NzLedger,0,26))
        endif
    endif
    call DestroyTimer(t)
    set t=null
    set c=null
endfunction
function NzReveal takes nothing returns nothing
    if GetAttacker()==gg_unit_U000_0163 then
        call UnitRemoveAbility(GetAttacker(),'Agho')
    endif
endfunction
function NzCloakEnd takes nothing returns nothing
    local timer t=GetExpiredTimer()
    if LoadReal(udg_NzLedger,0,27)<=NzClock()+.03 then
        call UnitRemoveAbility(gg_unit_U000_0163,'Agho')
    endif
    call DestroyTimer(t)
    set t=null
endfunction
'''
code+=flightend
casts+= [
block("call UnitAddAbility(c,'Amrf')","call UnitRemoveAbility(c,'Amrf')",'if not IsTerrainPathable(GetUnitX(c),GetUnitY(c),PATHING_TYPE_WALKABILITY) then','    call SaveReal(udg_NzLedger,0,25,GetUnitX(c))','    call SaveReal(udg_NzLedger,0,26,GetUnitY(c))','endif','call BlzSetUnitIntegerField(c,UNIT_IF_MOVE_TYPE,4)','call SetUnitPathing(c,false)','call SetUnitFlyHeight(c,220,650)','call SaveReal(udg_NzLedger,0,24,NzClock()+20)','call TimerStart(CreateTimer(),20,false,function NzFlightEnd)'),
block("call UnitAddAbility(c,'Agho')",'call SaveReal(udg_NzLedger,0,27,NzClock()+16)','call TimerStart(CreateTimer(),16,false,function NzCloakEnd)'),
block('call NzFreeze(u,4)','call NzSeal(GetUnitX(u),GetUnitY(u),120,4,200,180,145)'),
block('set a=RMinBJ(5000,GetWidgetLife(u))','call NzStrike(c,u,a)','call SetWidgetLife(c,GetWidgetLife(c)+a)','set a=RMinBJ(1000,GetUnitState(u,UNIT_STATE_MANA))','call SetUnitState(u,UNIT_STATE_MANA,GetUnitState(u,UNIT_STATE_MANA)-a)','call SetUnitState(c,UNIT_STATE_MANA,GetUnitState(c,UNIT_STATE_MANA)+a)','call NzBeam(u,c)'),
block(ring(460,3,'255,135,40'),que(460,8500,0,'FIRE',3,3)), 'call SaveReal(udg_NzLedger,GetHandleId(c),13,NzClock()+10)',
block(selfxy,ring(650,6,'135,35,160'),*(que(650,0,5,'DEATH',t) for t in [.05,3,6])),
block('if IsUnitType(u,UNIT_TYPE_SUMMONED) then','    call KillUnit(u)','else','    call UnitRemoveBuffs(u,true,false)','endif','call NzFx(FX_LIGHT,GetUnitX(u),GetUnitY(u),1.2)')]


castlogic=branch('id',[("'"+raw+"'",s) for raw,s in zip(codes+[f'Ag0{j}' for j in range(8)]+[f'Am0{j}' for j in range(6)],casts+guards+maidacts,strict=True)])
play=func('NzCast','nothing',r'''local unit c=GetTriggerUnit()
local unit u=GetSpellTargetUnit()
local integer id=GetSpellAbilityId()
local real x=GetSpellTargetX()
local real y=GetSpellTargetY()
local integer i
local real a
if id=='AzBK' then
    call NzMenu(1)
    return
elseif id=='AzGT' then
    call NzMenu(2)
    return
endif
if NzCooldown(id)>0 then
    if LoadBoolean(udg_NzLedger,0,20) then
        call NzSay("Momon fights with steel. Magic returns when Perfect Warrior ends.")
        return
    endif
    if u!=null and id!='Az63' and id!='Az70' and not NzEnemy(c,u) then
        return
    endif
    call SaveReal(udg_NzLedger,5,id,NzClock()+NzCooldown(id))
endif
'''+castlogic+'\nset u=null\nset c=null')


