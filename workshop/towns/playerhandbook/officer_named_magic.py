"""Keep named variations and their delayed hits visually consistent."""
from officer_cast_staging import replace_once,function
from officer_signatures import DESIGN
import re
# Each number selects one of that character's eight purpose-built impact models.
VARIANTS=[
'0127','0204','0175','6270','0522','0360','1032','2003','0213','3406','1234','1237','1206','0123','3501','1032','2063','2073','2075','3176','2103','0136','0123','3122','0132','3041','2730','1030','2027','0123','7034','0731','0322','2070','3042','0247','1073','0306','0363','1024','1603','3162','0023','0054'
]
assert len(VARIANTS)==44
def patch_shared(s):
    for a,row in enumerate(VARIANTS,1):
        old=function(s,'CourtLoad'+str(a))
        ids={int(n):(caster,raw) for caster,n,raw in re.findall(r"SaveInteger\(udg_NzLedger,'([^']+)',(\d+),'([^']+)'\)",old)}
        lines=[]
        for base in (24,32,40):
            for j,style in enumerate(row):
                caster,raw=ids[base+j]
                lines.append(f"    call SaveStr(udg_NzLedger,'{caster}','{raw}',"+chr(34)+'Cast'+chr(92)*2+caster+'V'+style+'.mdx'+chr(34)+')')
        s=replace_once(s,old,old.replace('endfunction','\n'.join(lines)+'\nendfunction'))
    old=function(s,'NzQueue');head,body=old.split('\n',1)
    inner=head.replace('function NzQueue ','function NzQueueStyle ').replace('real delay returns','real delay, integer style returns')+'\n'+body.replace('    call SaveReal(udg_NzLedger,k,10,scale)','    call SaveInteger(udg_NzLedger,k,12,style)\n    call SaveReal(udg_NzLedger,k,10,scale)')
    s=replace_once(s,old,inner+'\n'+head+'\n    call NzQueueStyle(c,target,x,y,radius,p,m,fx,scale,delay,0)\nendfunction')
    old=function(s,'NzLine');head,body=old.split('\n',1)
    inner=head.replace('function NzLine ','function NzLineStyle ').replace('string fx returns','string fx, integer style returns')+'\n'+body.replace('call NzQueue(','call NzQueueStyle(').replace('1.65,.12*i)','1.65,.12*i,style)')
    s=replace_once(s,old,inner+'\n'+head+'\n    call NzLineStyle(c,x,y,length,radius,power,fx,0)\nendfunction')
    old=function(s,'NzImpact')
    body=replace_once(old,'        else\n            call NzFx(LoadStr(udg_NzLedger,k,6),x,y,LoadReal(udg_NzLedger,k,10))','        elseif LoadInteger(udg_NzLedger,k,12)!=0 then\n            call NzSchoolCue(LoadStr(udg_NzLedger,k,6),x,y,LoadReal(udg_NzLedger,k,10)*.72,LoadReal(udg_NzLedger,k,11),LoadInteger(udg_NzLedger,k,12))\n        else\n            call NzFx(LoadStr(udg_NzLedger,k,6),x,y,LoadReal(udg_NzLedger,k,10))')
    s=replace_once(s,old,body)
    old=function(s,'NzFork');head,body=old.split('\n',1)
    start=body.index('        call DestroyEffect(AddSpecialEffectTarget(')
    end=body.index('        call NzStrike(',start)
    native=body[start:end].rstrip()
    themed='''        if style==0 or LoadInteger(udg_NzLedger,-25813,style)==4 then
'''+native+'''
        else
            call NzSchoolCue(path,GetUnitX(u),GetUnitY(u),.76,OfficerCueAngle(last,GetUnitX(u),GetUnitY(u)),style)
        endif
'''
    inner=head.replace('function NzFork ','function NzForkStyle ').replace('integer limit returns','integer limit, string path, integer style returns')
    s=replace_once(s,old,inner+'\n'+body[:start]+themed+body[end:]+'\n'+head+'\n    call NzForkStyle(c,target,limit,"",0)\nendfunction')
    old=function(s,'CourtAct');b=old;a=b.index('    if mech==4 then');last=b.index('    set arrivalAngle',a)
    b=b[:a]+'''    if HaveSavedString(udg_NzLedger,GetUnitTypeId(c),id) then
        set fx=LoadStr(udg_NzLedger,GetUnitTypeId(c),id)
    else
        set fx=CourtVfx(mech)
    endif
'''+b[last:]
    b=re.sub(r'local string fx="[^"]+"','local string fx',b)
    b=b.replace('call NzSchoolCue(CourtVfx(mech),','call NzSchoolCue(fx,')
    b=b.replace('call NzFork(c,u,p)','call NzForkStyle(c,u,p,fx,id)')
    b=re.sub(r'call NzQueue\(([^()\n]*(?:\([^\n]*?)?.*?)\)$',r'call NzQueueStyle(\1,id)',b,flags=re.M)
    b=b.replace('call NzLine(c,x,y,900.,240.,p,fx)','call NzLineStyle(c,x,y,900.,240.,p,fx,id)')
    return replace_once(s,old,b)
