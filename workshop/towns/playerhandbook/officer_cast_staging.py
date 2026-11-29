"""Apply visual corrections identified while recording the officer folios."""
from officer_film_art import *
def replace_once(s,old,new):
    assert s.count(old)==1,old
    return s.replace(old,new)
def function(s,name):
    return re.search(r'^function '+name+r' takes\b.*?^endfunction',s,re.M|re.S).group()
def visual_script(s):
    # A timer lets the engine release Channel's own animation before our turn of the wrist.
    # An active movement order keeps control of its legs.
    helpers=r'''
function OfficerCueAngle takes unit c, real x, real y returns real
    local real dx=x-GetUnitX(c)
    local real dy=y-GetUnitY(c)
    if dx*dx+dy*dy<1. then
        return GetUnitFacing(c)*bj_DEGTORAD
    endif
    return Atan2(dy,dx)
endfunction
function OfficerGestureRelease takes nothing returns nothing
    local timer t=GetExpiredTimer()
    local integer k=GetHandleId(t)
    local unit c=LoadUnitHandle(udg_NzLedger,k,1)
    local integer order=GetUnitCurrentOrder(c)
    if GetUnitTypeId(c)!=0 and GetWidgetLife(c)>.405 and order!=OrderId("move") and order!=OrderId("patrol") and order!=OrderId("smart") and order!=OrderId("attack") then
        call SetUnitAnimationByIndex(c,LoadInteger(udg_NzLedger,k,2))
        call QueueUnitAnimation(c,"stand")
    endif
    call FlushChildHashtable(udg_NzLedger,k)
    call DestroyTimer(t)
    set c=null
    set t=null
endfunction
function OfficerGesture takes unit c, integer slot returns nothing
    local timer t=CreateTimer()
    call SaveUnitHandle(udg_NzLedger,GetHandleId(t),1,c)
    call SaveInteger(udg_NzLedger,GetHandleId(t),2,slot)
    call TimerStart(t,.035,false,function OfficerGestureRelease)
    set t=null
endfunction
function OfficerTrajectory takes unit c, real x, real y, boolean rifle returns nothing
    local real a=OfficerCueAngle(c,x,y)
    local real sx=GetUnitX(c)+Cos(a)*54.+Sin(a)*9.
    local real sy=GetUnitY(c)+Sin(a)*54.-Cos(a)*9.
    local location p=Location(sx,sy)
    local real z=GetLocationZ(p)+GetUnitFlyHeight(c)+64.
    local lightning beam
    local timer t
    if (sx-x)*(sx-x)+(sy-y)*(sy-y)>1600. then
        call MoveLocation(p,x,y)
        if rifle then
            set beam=AddLightningEx("DRAL",true,sx,sy,z,x,y,GetLocationZ(p)+34.)
            call SetLightningColor(beam,.93,.75,.40,.50)
        else
            set beam=AddLightningEx("CLPB",true,sx,sy,z,x,y,GetLocationZ(p)+38.)
            call SetLightningColor(beam,.66,.76,1.,.82)
        endif
        set t=CreateTimer()
        call SaveLightningHandle(udg_NzLedger,GetHandleId(t),0,beam)
        if rifle then
            call TimerStart(t,.075,false,function NzBeamEnd)
        else
            call TimerStart(t,.19,false,function NzBeamEnd)
        endif
    endif
    call RemoveLocation(p)
    set p=null
    set t=null
    set beam=null
endfunction
'''
    cleanup=function(s,'NzBeamEnd')
    s=replace_once(s,cleanup+'\n','')
    s=replace_once(s,'function NzImpact takes',cleanup+'\n'+helpers+'\nfunction NzImpact takes')
    original=function(s,'NzImpact')
    old='        call NzFx(LoadStr(udg_NzLedger,k,6),x,y,LoadReal(udg_NzLedger,k,10))'
    new='''        if SubString(LoadStr(udg_NzLedger,k,6),0,5)=="Cast\\\\" then
            call NzCastCue(LoadStr(udg_NzLedger,k,6),x,y,LoadReal(udg_NzLedger,k,10)*.76,LoadReal(udg_NzLedger,k,11))
        else
    '''+old+'''
        endif'''
    s=replace_once(s,original,replace_once(original,old,new))
    old='    call SaveReal(udg_NzLedger,k,10,scale)\n    call TimerStart(t,delay,false,function NzImpact)'
    s=replace_once(s,old,old.replace('    call TimerStart','    if target!=null then\n        call SaveReal(udg_NzLedger,k,11,OfficerCueAngle(c,GetUnitX(target),GetUnitY(target)))\n    else\n        call SaveReal(udg_NzLedger,k,11,OfficerCueAngle(c,x,y))\n    endif\n    call TimerStart'))
    original=function(s,'CourtAct');block=original
    old='    call NzSchoolCue(CourtVfx(mech),x,y,1.05,Atan2(y-GetUnitY(c),x-GetUnitX(c)),id)'
    # Movement marks go where the unit actually landed. A guard, shot, and order each get a different gesture.
    pose=[0,11,10,9,10,8,2,2,8,0,8,10,10,0,10,10,10,8,0,9,10,11,11,11,0,8,11,10,10,10,2,11,11,10,11,10,11,11,0,11,0,11,0,11,0,10,9]
    families={}
    for mech,slot in enumerate(pose):
        if mech and slot:families.setdefault(slot,[]).append(mech)
    gestures='\n'.join(('    if ' if i==0 else '    elseif ')+' or '.join('mech=='+str(m) for m in mechs)+' then\n        call OfficerGesture(c,'+str(slot)+')' for i,(slot,mechs) in enumerate(families.items()))+'\n    endif'
    block=replace_once(block,old,gestures+'\n    if mech!=9 and mech!=24 and mech!=42 then\n        call NzSchoolCue(CourtVfx(mech),x,y,1.05,OfficerCueAngle(c,x,y),id)\n    endif')
    for move in ('call SetUnitPosition(c,x,y)','call SetUnitPosition(c,GetUnitX(gg_unit_U000_0163)+160.,GetUnitY(gg_unit_U000_0163))','call SetUnitPosition(c,x+85,y)'):
        block=replace_once(block,move,move+'\n            call NzSchoolCue(CourtVfx(mech),GetUnitX(c),GetUnitY(c),1.05,arrivalAngle,id)')
    block=replace_once(block,'    local integer family=CourtFamily(id)','    local integer family=CourtFamily(id)\n    local real arrivalAngle')
    block=replace_once(block,gestures,'    set arrivalAngle=OfficerCueAngle(c,x,y)\n'+gestures)
    s=replace_once(s,original,block)
    for actor in range(44):
        old=function(s,'CompanyArt'+str(actor));b=old
        b,n=re.subn(r'call SetUnitAnimationByIndex\(c,(\d+)\)\s+call QueueUnitAnimation\(c,"stand"\)',r'call OfficerGesture(c,\1)',b)
        assert n==8,(actor,n)
        b=b.replace('set angle=Atan2(y-oy,x-ox)','set angle=OfficerCueAngle(c,x,y)')
        if actor in (10,11):
            for raw in (('Rv17','Rw16','Rw17') if actor==10 else ('Rv19','Rw1A')):
                pattern=r"(id=='"+raw+r"' then.*?call NzCastCue\(fx,x,y,\.72,angle\))"
                b,n=re.subn(pattern,r'\1'+'\n    call OfficerTrajectory(c,x,y,'+('true' if actor==11 else 'false')+')',b,count=1,flags=re.S)
                assert n,(actor,raw)
        s=replace_once(s,old,b)
    old=function(s,'NzImpact')
    trace='        if target!=null and LoadStr(udg_NzLedger,k,6)=="Cast'+chr(92)*2+'EM03V2.mdx" then\n            call OfficerTrajectory(c,x,y,true)\n        endif\n'
    s=replace_once(s,old,replace_once(old,'        if m==10 then',trace+'        if m==10 then'))
    return s
if __name__=='__main__':
    with ZipFile(dist/'World-Editor-Sources.zip') as z:
        s=z.read('war3map.j').decode().replace('\r\n','\n')
        writefile('war3map.j',visual_script(s).replace('\n','\r\n').encode())
        compilej(patchdir/'war3map.j')
