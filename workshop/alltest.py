# Generate orders and targets from the exact packaged object data to exercise live Warcraft command dispatch.
from objects import *
from mpq import *
from pathlib import Path
import sys
tag=sys.argv[1]
script=Path('mod/war3map.j').read_text(encoding='utf-8')
rows=parse(Path('mod/war3map.w3a').read_bytes(),True)[1]
rows=[r for r in rows if r[1] not in ('AzBK','AzGT')];rows.sort(key=lambda r:(r[1]=='Az60',not r[1].startswith('Az'),r[1]))
def lookup(name,ret,values):
 body='\n'.join(('if' if j==0 else 'elseif')+' i=='+str(j)+' then\nreturn '+v for j,v in enumerate(values))+'\nendif'
 return f'function {name} takes integer i returns {ret}\n{body}\nreturn '+('""' if ret=='string' else '0')+'\nendfunction\n'
def vals(row):return {v[0]:v[4] for v in row[2]}
info=[(r[1],vals(r)['Ncl6'],vals(r)['Ncl2']) for r in rows]
defs=lookup('NzTestID','integer',["'"+id+"'" for id,_,_ in info])+lookup('NzTestOrder','string',['"'+o+'"' for _,o,_ in info])+lookup('NzTestShape','integer',[str(v) for _,_,v in info])
defs+=lookup('NzTestOwner','integer',[str(0 if id.startswith('Az') else 1+int(id[-1]) if id.startswith('Ag') else 9+int(id[-1])) for id,_,_ in info])
defs+=lookup('NzTestPage','integer',[str(int(id[2]) if id.startswith('Az') else -1) for id,_,_ in info])
defs+=r'''
function NzTestLog takes string line, string dest returns nothing
    call PreloadGenClear()
    call PreloadGenStart()
    call Preload(line)
    call PreloadGenEnd("NazarickTests\\TAG_"+dest+".txt")
endfunction
function NzTestRun takes nothing returns nothing
    local integer half=LoadInteger(udg_NzLedger,-89,1)
    local integer i=half/2
    local integer id
    local unit c
    local unit u
    local real x
    local real y
    local boolean ok
    local string fail=LoadStr(udg_NzLedger,-89,7)
    local integer test
    if i>=54 then
        call NzTestLog("Completed 54; missed:"+fail,"final")
        call PauseTimer(GetExpiredTimer())
        return
    endif
    set id=NzTestID(i)
    set c=LoadUnitHandle(udg_NzLedger,4,NzTestOwner(i))
    if ModuloInteger(half,2)==0 then
        if i>0 then
            set test=NzTestID(i-1)
            if LoadInteger(udg_NzLedger,-90,test)==0 then
                set fail=fail+" "+I2S(i-1)
                call SaveStr(udg_NzLedger,-89,7,fail)
            endif
        endif
        call IssueImmediateOrder(c,"stop")
        call SetUnitPosition(c,21900,-6500)
        call SetUnitFacing(c,0)
        call SetUnitInvulnerable(c,true)
        call BlzSetUnitWeaponBooleanField(c,UNIT_WEAPON_BF_ATTACKS_ENABLED,0,false)
        if NzTestPage(i)>=0 then
            call NzPage(NzTestPage(i))
        endif
        call SetUnitState(c,UNIT_STATE_MANA,BlzGetUnitMaxMana(c))
        set x=GetUnitX(c)
        set y=GetUnitY(c)
        if id=='Az70' or id=='Az63' then
            set u=c
        else
            set u=CreateUnit(Player(PLAYER_NEUTRAL_AGGRESSIVE),'hkni',x+235,y,180)
            call BlzSetUnitMaxHP(u,300000)
            call SetWidgetLife(u,300000)
            call BlzSetUnitWeaponBooleanField(u,UNIT_WEAPON_BF_ATTACKS_ENABLED,0,false)
        endif
        call SaveUnitHandle(udg_NzLedger,-89,2,u)
    else
        set u=LoadUnitHandle(udg_NzLedger,-89,2)
        if NzTestShape(i)==0 then
            set ok=IssueImmediateOrder(c,NzTestOrder(i))
        elseif NzTestShape(i)==1 then
            set ok=IssueTargetOrder(c,NzTestOrder(i),u)
        else
            set ok=IssuePointOrder(c,NzTestOrder(i),GetUnitX(c)+280,GetUnitY(c))
        endif
        call NzTestLog("case "+I2S(i)+" order "+NzTestOrder(i)+" dispatched "+I2S(GetUnitCurrentOrder(c))+" missed:"+fail,"progress")
    endif
    call SaveInteger(udg_NzLedger,-89,1,half+1)
    set c=null
    set u=null
endfunction
'''.replace('TAG',tag).replace('call NzTestLog("Completed 54;', 'if LoadInteger(udg_NzLedger,-90,NzTestID(53))==0 then\n            set fail=fail+" 53"\n        endif\n        call NzTestLog("Completed 54;')
script=script.replace('function main takes',defs+'\nfunction main takes').replace('    call RunInitializationTriggers(  )','    call RunInitializationTriggers(  )\n    call TimerStart(CreateTimer(),1.2,true,function NzTestRun)')
hook='    call NzCastArt(c,u,id,x,y)'
assert script.count(hook)==1
script=script.replace(hook,hook+'\n    call SaveInteger(udg_NzLedger,-90,id,1)')
script=script.replace('    call BlzPauseUnitEx(u,true)','    call BlzPauseUnitEx(u,true)')
p=root/'alltest.j';p.write_text(script,encoding='utf-8');target=root/('QA-'+tag+'.w3x');shutil.copyfile(root/'Sovereign.w3x',target)
h=opened(target,False);assert add(h,str(p),b'war3map.j',0x80000200,2,2);cl(h)
Path('cases.txt').write_text('\n'.join(str(i)+' '+str(x) for i,x in enumerate(info)))

