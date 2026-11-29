"""Build a private, sequential camera test of the installed officer folios."""
from finish_spell_library import *
from books import fun
import sys
film=work/'officer-film'
film.mkdir(exist_ok=True)
def build(start,end,only=None):
    with ZipFile(dist/'World-Editor-Sources.zip') as z:
        altered=os.environ.get('NAZ_FILM_BUILD')=='patched'
        s=((film/'patch/war3map.j').read_bytes() if altered else z.read('war3map.j')).decode().replace('\r\n','\n')
        defs={r[1]:{m[0]:m[4] for m in r[2]} for r in parse(z.read('war3map.w3a'),True)[1]}
    chosen=[int(v) for v in os.environ.get('NAZ_FILM_OFFICERS','').split(',') if v] or list(range(start,end+1))
    assert chosen==sorted(set(chosen)) and chosen[0]==start and chosen[-1]==end
    calls=[];idx={}
    nexts=['function FilmNextActor takes integer a returns integer']
    for actor,next_actor in zip(chosen,chosen[1:]):
        nexts+=['    if a=='+str(actor)+' then','        return '+str(next_actor),'    endif']
    calls.append('\n'.join(nexts+[f'    return {end+1}','endfunction']))
    for a in range(1,45):
        tab=re.findall(r"SaveInteger\(udg_NzLedger,'[^']+',(\d+),'([^']+)'\)",fun('CourtLoad'+str(a)))
        assert len(tab)==48
        lines=[]
        for slot,raw in tab:
            d=defs[raw];target=d['Ncl2'];friend='friend' in d['atar'] and 'enemy' not in d['atar']
            lines.extend([f"call SaveInteger(udg_NzLedger,-28261,{slot},'{raw}')",f'call SaveStr(udg_NzLedger,-28262,{slot},"{d["Ncl6"]}")',f'call SaveInteger(udg_NzLedger,-28263,{slot},{target+(10 if friend else 0)})'])
            idx[f'{a:02}-{int(slot):02}']=[raw,d['anam'],target,friend]
        calls.append(f"function FilmSlots{a} takes nothing returns nothing\n"+'\n'.join(lines)+'\nendfunction')
    (film/'index.json').write_text(json.dumps(idx,indent=1))
    drive=r'''
function FilmLog takes string phase returns nothing
    call PreloadGenClear()
    call PreloadGenStart()
    call Preload("FILM "+I2S(LoadInteger(udg_NzLedger,-28260,0))+" "+I2S(LoadInteger(udg_NzLedger,-28260,1))+" "+phase)
    call PreloadGenEnd("NazarickTests\\officer-film-live.txt")
endfunction
function FilmCastEvent takes nothing returns nothing
    if GetTriggerUnit()==LoadUnitHandle(udg_NzLedger,-28260,3) and GetSpellAbilityId()==LoadInteger(udg_NzLedger,-28260,8) then
        call SaveBoolean(udg_NzLedger,-28260,7,true)
        call SaveBoolean(udg_NzLedger,-28270,LoadInteger(udg_NzLedger,-28260,0)*48+LoadInteger(udg_NzLedger,-28260,1),true)
        call FilmLog("cast")
    endif
endfunction
function FilmRoomResult takes nothing returns nothing
    local unit u=LoadUnitHandle(udg_NzLedger,-28260,22)
    local integer slot=LoadInteger(udg_NzLedger,-28260,24)
    call PreloadGenClear()
    call PreloadGenStart()
    call Preload("Slot "+I2S(slot)+" before reset at "+I2S(LoadInteger(udg_NzLedger,-28260,25))+" / "+I2S(LoadInteger(udg_NzLedger,-28260,26))+"; king "+I2S(R2I(GetUnitX(gg_unit_U000_0163)))+" / "+I2S(R2I(GetUnitY(gg_unit_U000_0163)))+"; type after reset "+I2S(GetUnitTypeId(u)))
    call Preload("Entry marker "+I2S(LoadInteger(udg_NzLedger,-28260,28))+"; inside on entry "+I2S(IntegerTertiaryOp(LoadBoolean(udg_NzLedger,-28260,27),1,0))+"; occupied after reset "+I2S(IntegerTertiaryOp(HaveSavedHandle(udg_NzLedger,-14502,slot),1,0)))
    if slot>0 and LoadBoolean(udg_NzLedger,-28260,27) and not HaveSavedHandle(udg_NzLedger,-14502,slot) and GetUnitTypeId(u)==0 then
        call Preload("Room summon stayed inside and was removed by Reset")
    else
        call Preload("Room summon check failed")
    endif
    call PreloadGenEnd("NazarickTests\\officer-film-room.txt")
    set u=null
endfunction
function FilmRoomCheck takes nothing returns nothing
    local unit u=LoadUnitHandle(udg_NzLedger,-28260,22)
    local integer j=1
    loop
        exitwhen j>96
        if LoadUnitHandle(udg_NzLedger,-14502,j)==u then
            call SaveInteger(udg_NzLedger,-28260,24,j)
            exitwhen true
        endif
        set j=j+1
    endloop
    call SaveInteger(udg_NzLedger,-28260,25,R2I(GetUnitX(u)))
    call SaveInteger(udg_NzLedger,-28260,26,R2I(GetUnitY(u)))
    call SaveInteger(udg_NzLedger,-28260,28,LoadInteger(udg_NzLedger,GetHandleId(u),-14507))
    call SaveBoolean(udg_NzLedger,-28260,27,VaultInside(u) and LoadInteger(udg_NzLedger,GetHandleId(u),-14507)==1)
    call VaultClear(false)
    call TimerStart(CreateTimer(),.35,false,function FilmRoomResult)
    set u=null
endfunction
function FilmRoomStart takes nothing returns nothing
    call SetUnitX(gg_unit_U000_0163,-28500.)
    call SetUnitY(gg_unit_U000_0163,-28000.)
    call SaveUnitHandle(udg_NzLedger,-28260,22,NzRaise(Player(5),'hfoo',-27530.,-27480.,30.))
    call TimerStart(CreateTimer(),.4,false,function FilmRoomCheck)
endfunction
function FilmCamera takes nothing returns nothing
    local integer n=LoadInteger(udg_NzLedger,-28260,1)
    local integer actor=LoadInteger(udg_NzLedger,-28260,0)
    if actor==23 then
        call SetCameraField(CAMERA_FIELD_TARGET_DISTANCE,950.,0.)
    elseif actor==16 then
        call SetCameraField(CAMERA_FIELD_TARGET_DISTANCE,1270.,0.)
    else
        call SetCameraField(CAMERA_FIELD_TARGET_DISTANCE,635.,0.)
    endif
    call SetCameraField(CAMERA_FIELD_ANGLE_OF_ATTACK,326.,0.)
    if n<24 then
        call SetCameraField(CAMERA_FIELD_ROTATION,74.,0.)
    else
        call SetCameraField(CAMERA_FIELD_ROTATION,119.,0.)
    endif
    if actor==23 then
        call SetCameraField(CAMERA_FIELD_ZOFFSET,95.,0.)
    elseif actor==16 then
        call SetCameraField(CAMERA_FIELD_ZOFFSET,145.,0.)
    else
        call SetCameraField(CAMERA_FIELD_ZOFFSET,52.,0.)
    endif
    call SetCameraPosition(-27527.,-27512.)
endfunction
function FilmAdvance takes nothing returns nothing
    local timer t=GetExpiredTimer()
    local integer a=LoadInteger(udg_NzLedger,-28260,0)
    local integer n=LoadInteger(udg_NzLedger,-28260,1)
    local integer phase=LoadInteger(udg_NzLedger,-28260,2)
    local unit c=LoadUnitHandle(udg_NzLedger,-28260,3)
    local unit v=LoadUnitHandle(udg_NzLedger,-28260,4)
    local integer raw
    local integer mode
    local string order
    local real delay=.055
    local real cx=-27632.
    local real cy=-27480.
    local real tx=cx+260.
    local real ty=cy-80.
    local group g
    local unit w
    local integer side=PLAYER_NEUTRAL_AGGRESSIVE
    local integer check=0
    local string missing=""
    if a>LAST then
        call SaveBoolean(udg_NzLedger,-28260,98,true)
        call FilmLog("done")
        call DestroyTimer(t)
        return
    endif
    if phase==0 then
        loop
            exitwhen check==48
            call RemoveSavedBoolean(udg_NzLedger,-28270,a*48+check)
            set check=check+1
        endloop
        call SaveBoolean(udg_NzLedger,-14500,90,true)
        call ExecuteFunc("FilmSlots"+I2S(a))
        set c=CreateUnit(Player(5),NzUnitId(a),cx-145.,cy+55.,338.)
        call SaveUnitHandle(udg_NzLedger,-28260,3,c)
        call SetUnitInvulnerable(c,true)
        call SaveInteger(udg_NzLedger,GetHandleId(c),-14507,1)
        call SaveBoolean(udg_NzLedger,-14500,90,false)
        call SetUnitAcquireRange(c,0.)
        call UnitRemoveAbility(c,'Aatk')
        call SelectUnitForPlayerSingle(c,Player(5))
        call FogEnable(false)
        call FogMaskEnable(false)
        call SetFloatGameState(GAME_STATE_TIME_OF_DAY,12.)
        call SuspendTimeOfDay(true)
        call SetCameraField(CAMERA_FIELD_TARGET_DISTANCE,750.,0.)
        call SetCameraField(CAMERA_FIELD_ANGLE_OF_ATTACK,324.,0.)
        call SetCameraField(CAMERA_FIELD_ROTATION,90.,0.)
        call SetCameraPosition(cx+110.,cy-20.)
        call IssuePointOrder(c,"move",cx+65.,cy-30.)
        call ClearTextMessages()
        call DisplayTimedTextToPlayer(GetLocalPlayer(),0.,0.,2.,NzName(a))
        call FilmLog("walk")
        set delay=1.35
        set phase=1
    elseif phase==1 then
        if GetWidgetLife(c)<=.405 or GetUnitTypeId(c)==0 then
            call SaveBoolean(udg_NzLedger,-14500,90,true)
            call RemoveUnit(c)
            set c=CreateUnit(Player(5),NzUnitId(a),cx,cy,338.)
            call SaveInteger(udg_NzLedger,GetHandleId(c),-14507,1)
            call SaveUnitHandle(udg_NzLedger,-28260,3,c)
            call SaveBoolean(udg_NzLedger,-14500,90,false)
            call SetUnitInvulnerable(c,true)
            call SetUnitAcquireRange(c,0.)
            call UnitRemoveAbility(c,'Aatk')
            call SelectUnitForPlayerSingle(c,Player(5))
        endif
        call RemoveUnit(v)
        set g=CreateGroup()
        call GroupEnumUnitsInRange(g,cx,cy,1200.,null)
        loop
            set w=FirstOfGroup(g)
            exitwhen w==null
            call GroupRemoveUnit(g,w)
            if w!=c and (IsUnitType(w,UNIT_TYPE_SUMMONED) or GetOwningPlayer(w)==Player(5) and not IsUnitType(w,UNIT_TYPE_HERO)) then
                call RemoveUnit(w)
            endif
        endloop
        call DestroyGroup(g)
        call IssueImmediateOrder(c,"stop")
        call SetUnitTimeScale(c,1.)
        call SetUnitX(c,cx)
        call SetUnitY(c,cy)
        call BlzSetUnitFacingEx(c,343.)
        call SetUnitState(c,UNIT_STATE_MANA,GetUnitState(c,UNIT_STATE_MAX_MANA))
        call CourtEquip(c,n/4)
        set raw=LoadInteger(udg_NzLedger,-28261,n)
        call SaveInteger(udg_NzLedger,-28260,8,raw)
        call SaveReal(udg_NzLedger,GetHandleId(c),raw,0.)
        call SaveReal(udg_NzLedger,GetHandleId(c),CourtFamily(raw),0.)
        call BlzEndUnitAbilityCooldown(c,raw)
        set mode=LoadInteger(udg_NzLedger,-28263,n)
        if mode>=10 then
            set side=5
        endif
        call SaveBoolean(udg_NzLedger,-14500,90,true)
        set v=CreateUnit(Player(side),'hfoo',tx,ty,160.)
        call SaveInteger(udg_NzLedger,GetHandleId(v),-14507,1)
        call SaveBoolean(udg_NzLedger,-14500,90,false)
        call SetUnitScale(v,.7,.7,.7)
        call SetUnitX(v,tx)
        call SetUnitY(v,ty)
        call PauseUnit(v,true)
        call BlzSetUnitMaxHP(v,300000)
        call SetWidgetLife(v,140000.)
        call SaveUnitHandle(udg_NzLedger,-28260,4,v)
        call SaveBoolean(udg_NzLedger,-28260,7,false)
        call SaveInteger(udg_NzLedger,-28260,23,0)
        call FilmLog("aim")
        set phase=2
    elseif phase==2 then
        set mode=ModuloInteger(LoadInteger(udg_NzLedger,-28263,n),10)
        set order=LoadStr(udg_NzLedger,-28262,n)
        if mode==0 then
            call IssueImmediateOrder(c,order)
        elseif mode==1 then
            call IssueTargetOrder(c,order,v)
        else
            call IssuePointOrder(c,order,tx,ty)
        endif
        set phase=3
        if n<4 or n>=44 then
            set delay=1.15
        else
            set delay=.68
        endif
    else
        if not LoadBoolean(udg_NzLedger,-28260,7) and LoadInteger(udg_NzLedger,-28260,23)==0 then
            call SaveInteger(udg_NzLedger,-28260,23,1)
            call TimerStart(t,.60,false,function FilmAdvance)
            return
        endif
        if not LoadBoolean(udg_NzLedger,-28260,7) then
            call FilmLog("miss")
            set delay=.18
        endif
        set n=n+1
        if n==48 then
            loop
                exitwhen check==48
                if not LoadBoolean(udg_NzLedger,-28270,a*48+check) then
                    set missing=missing+" "+I2S(check)
                endif
                set check=check+1
            endloop
            call PreloadGenClear()
            call PreloadGenStart()
            call Preload("OFFICER "+I2S(a)+" MISSING"+missing+" END")
            call PreloadGenEnd("NazarickTests\\officer-film-proof-"+I2S(a)+".txt")
            call RemoveUnit(v)
            call RemoveUnit(c)
            if LoadBoolean(udg_NzLedger,-28260,99) then
                set a=LAST+1
                call SaveBoolean(udg_NzLedger,-28260,99,false)
            else
                set a=FilmNextActor(a)
            endif
            set n=0
            set phase=0
        else
            set phase=1
        endif
    endif
    call SaveInteger(udg_NzLedger,-28260,0,a)
    call SaveInteger(udg_NzLedger,-28260,1,n)
    call SaveInteger(udg_NzLedger,-28260,2,phase)
    call SetCameraPosition(cx+105.,cy-32.)
    call SetCameraField(CAMERA_FIELD_ZOFFSET,65.,0.)
    call TimerStart(t,delay,false,function FilmAdvance)
endfunction
function FilmRepeat takes nothing returns nothing
    local integer a=S2I(SubString(GetEventPlayerChatString(),6,9))
    if a>=1 and a<=LAST and LoadBoolean(udg_NzLedger,-28260,98) then
        call SaveBoolean(udg_NzLedger,-28260,98,false)
        call SaveBoolean(udg_NzLedger,-28260,99,true)
        call SaveInteger(udg_NzLedger,-28260,0,a)
        call SaveInteger(udg_NzLedger,-28260,1,0)
        call SaveInteger(udg_NzLedger,-28260,2,0)
        call TimerStart(CreateTimer(),.12,false,function FilmAdvance)
    endif
endfunction
function FilmStart takes nothing returns nothing
    local trigger tr=CreateTrigger()
    local trigger replay=CreateTrigger()
    call TriggerRegisterPlayerChatEvent(replay,Player(5),"-film ",false)
    call TriggerAddAction(replay,function FilmRepeat)
    call TriggerRegisterAnyUnitEventBJ(tr,EVENT_PLAYER_UNIT_SPELL_EFFECT)
    call TriggerAddAction(tr,function FilmCastEvent)
    call SaveInteger(udg_NzLedger,-28260,0,FIRST)
    call SetGameSpeed(MAP_SPEED_FASTEST)
    call SetUnitPosition(gg_unit_U000_0163,-28500.,-28000.)
    call ShowUnit(gg_unit_U000_0163,false)
    call TimerStart(CreateTimer(),2.2,false,function FilmRoomStart)
    call TimerStart(CreateTimer(),.12,true,function FilmCamera)
    call TimerStart(CreateTimer(),3.1,false,function FilmAdvance)
endfunction
'''.replace('FIRST',str(start)).replace('LAST',str(end))
    s=s.replace('function main takes','\n'.join(calls)+'\n'+drive+'\nfunction main takes')
    s=s.replace('    call RunInitializationTriggers(  )','    call RunInitializationTriggers(  )\n    call FilmStart()')
    f=film/'war3map.j';f.write_bytes(s.replace('\n','\r\n').encode());compilej(f)
    base=film/'reviewed.pending' if altered else active
    if altered:assert digest(base)==(film/'checked.sha').read_text()
    p=film/'OfficerFilmQA.w3x';shutil.copyfile(base,p)
    h=opened(p,False)
    try:assert add(h,str(f),b'war3map.j',0x80000200,2,2)
    finally:cl(h)
if __name__=='__main__':build(int(sys.argv[1]),int(sys.argv[2]))
