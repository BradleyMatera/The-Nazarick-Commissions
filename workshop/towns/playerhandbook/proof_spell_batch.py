"""Private integration test. Exercise every equipped officer page in Warcraft, with one cast per distinct officer ability."""
from spell_presentation import *
from books import fun,nums
from datetime import datetime
label=datetime.now().strftime('art-%m%d-%H%M%S')
(audit/'qa-tag').write_text(label)
s=(out/'war3map.j').read_text(encoding='utf8')
z=ZipFile(dist/'World-Editor-Sources.zip')
defs={r[1]:{m[0]:m[4] for m in r[2]} for r in parse((out/'war3map.w3a').read_bytes(),True)[1]}
# Index all 2,172 equipped slots and their live button paths, separately from handler dispatch.
ids=[]
for i in range(45):
    table=nums if i==0 else {int(k):v for k,v in re.findall(r"call SaveInteger\(udg_NzLedger,'[^']+',(\d+),'([^']+)'\)",fun('CourtLoad'+str(i)))}
    ids.append([v for _,v in sorted(table.items())])
groups=[]
for i,group in enumerate(ids):
    lines=[f'function VisualList{i} takes nothing returns nothing']
    for j,raw in enumerate(group):
        ix=sum(len(g) for g in ids[:i])+j
        lines.extend([f"    call SaveInteger(udg_NzLedger,-25901,{ix},'{raw}')",f'    call SaveInteger(udg_NzLedger,-25902,{ix},{i})',f'    call SaveInteger(udg_NzLedger,-25903,{ix},{j})'])
        icon=defs[raw]['aart'].replace('\\','\\\\')
        lines.append(f'    call SaveStr(udg_NzLedger,-25904,{ix},"{icon}")')
    groups.append('\n'.join(lines+['endfunction']))
# The isolated harness supplies event arguments to the unchanged spell resolver body.
event_header="""function EntResolveSpell takes nothing returns nothing
    local unit c=GetTriggerUnit()
    local unit u=GetSpellTargetUnit()
    local integer id=GetSpellAbilityId()
    local real x=GetSpellTargetX()
    local real y=GetSpellTargetY()"""
assert s.count(event_header)==1
s=s.replace(event_header,'function VisualResolve takes unit c,unit u,integer id,real x,real y returns nothing')
end=s.index('endfunction',s.index('function VisualResolve'))+len('endfunction')
s=s[:end].replace('elseif GetSpellTargetX()==0 and GetSpellTargetY()==0 then','elseif x==0 and y==0 then')+s[end:]
end=s.index('endfunction',s.index('function VisualResolve'))+len('endfunction')
s=s[:end]+"""
function EntResolveSpell takes nothing returns nothing
    call VisualResolve(GetTriggerUnit(),GetSpellTargetUnit(),GetSpellAbilityId(),GetSpellTargetX(),GetSpellTargetY())
endfunction
"""+s[end:]
additional=[k for k in defs if k[:2] in ('Pg','Pf','Ag','Am') or k in ('AzBK','AzGT','CFlb')]
assert len(additional)==139
for first in range(0,len(additional),45):
    names=additional[first:first+45]
    lines=[f'function VisualExtra{first//45} takes nothing returns nothing']
    for i,k in enumerate(names,first):
        path=defs[k]['aart'].replace(chr(92),chr(92)*2)
        lines.extend([f"    call SaveInteger(udg_NzLedger,-25906,{i},'{k}')",f'    call SaveStr(udg_NzLedger,-25908,{i},"{path}")'])
    groups.append(chr(10).join(lines+['endfunction']))
residents=[k for k in defs if k.startswith(('tA','tD'))];assert len(residents)==120
for first in range(0,120,40):
    lines=[f'function VisualCivicPaths{first//40} takes nothing returns nothing']
    for k in residents[first:first+40]:
        path=defs[k]['aart'].replace(chr(92),chr(92)*2)
        lines.append(f"    call SaveStr(udg_NzLedger,-25910,'{k}',"+chr(34)+path+chr(34)+")")
    groups.append(chr(10).join(lines+['endfunction']))
log=r'''function VisualLog takes string key,string value returns nothing
    call PreloadGenClear()
    call PreloadGenStart()
    call Preload(value)
    call PreloadGenEnd("NazarickTests\\TAG_"+key+".txt")
endfunction
'''.replace('TAG',label)
# A probe counts the actual authored effect constructed on the spell path, before the effect is freed.
needle='    call BlzSetSpecialEffectYaw(e,angle)'
assert s.count(needle)==1
s=s.replace(needle,needle+'''
    if LoadBoolean(udg_NzLedger,-25909,9) and e!=null then
        call SaveBoolean(udg_NzLedger,-25909,7,true)
    endif''')
drive=r'''
function VisualAuditTick takes nothing returns nothing
    local integer n=LoadInteger(udg_NzLedger,-25909,0)
    local integer ix
    local integer raw
    local integer actor
    local integer slot
    local integer i=0
    local integer family
    local unit c
    local unit dummy
    local integer bank
    local real x=17000.
    local real y=-12300.
    local boolean confirmed
    if n<45 then
        call ExecuteFunc("VisualList"+I2S(n))
        if n<3 then
            call ExecuteFunc("VisualCivicPaths"+I2S(n))
        endif
        if n<4 then
            call ExecuteFunc("VisualExtra"+I2S(n))
        endif
    elseif n<2217 then
        set ix=n-45
        set raw=LoadInteger(udg_NzLedger,-25901,ix)
        set actor=LoadInteger(udg_NzLedger,-25902,ix)
        set slot=LoadInteger(udg_NzLedger,-25903,ix)
        if BlzGetAbilityIcon(raw)==LoadStr(udg_NzLedger,-25904,ix) then
            call SaveInteger(udg_NzLedger,-25909,1,LoadInteger(udg_NzLedger,-25909,1)+1)
        endif
        if actor==0 then
            set c=gg_unit_U000_0163
            set dummy=CreateUnit(Player(PLAYER_NEUTRAL_AGGRESSIVE),'hfoo',x+125.,y,180.)
            call BlzSetUnitMaxHP(dummy,250000)
            call SetWidgetLife(dummy,220000.)
            call SetUnitPosition(c,x,y)
            call VisualResolve(c,dummy,raw,x+125.,y)
            call SaveInteger(udg_NzLedger,-25909,4,1+LoadInteger(udg_NzLedger,-25909,4))
            call RemoveUnit(dummy)
        endif
        if actor>0 and not HaveSavedBoolean(udg_NzLedger,-25905,raw) then
            call SaveBoolean(udg_NzLedger,-25905,raw,true)
            set c=LoadUnitHandle(udg_NzLedger,4,actor)
            if c==null or GetUnitTypeId(c)==0 then
                call NzRecall(actor,false)
                set c=LoadUnitHandle(udg_NzLedger,4,actor)
            endif
            if c==null then
                call VisualLog("missing"+I2S(ix),"No actor "+I2S(actor))
            else
                if GetWidgetLife(c)<=.405 then
                    call ReviveHero(c,x,y,false)
                endif
                call ShowUnit(c,true)
                call SetUnitX(c,x)
                call SetUnitY(c,y)
                call CourtEquip(c,slot/4)
                set dummy=CreateUnit(Player(PLAYER_NEUTRAL_AGGRESSIVE),'hfoo',x+120.,y,180.)
                call PauseUnit(dummy,true)
                call BlzSetUnitMaxHP(dummy,200000)
                call SetWidgetLife(dummy,155000.)
                if raw>='Rv00' and raw<='RwZZ' then
                    call SaveReal(udg_NzLedger,GetHandleId(c),raw,0.)
                else
                    set family=CourtFamily(raw)
                    call SaveReal(udg_NzLedger,GetHandleId(c),family,0.)
                endif
                call SaveBoolean(udg_NzLedger,-25909,7,false)
                call SaveBoolean(udg_NzLedger,-25909,9,true)
                if raw>='Rv00' and raw<='RwZZ' then
                    call CompanyCast(c,dummy,raw,x+120.,y)
                else
                    call CourtAct(c,dummy,raw,x+120.,y)
                endif
                call SaveBoolean(udg_NzLedger,-25909,9,false)
                set confirmed=LoadBoolean(udg_NzLedger,-25909,7)
                if confirmed then
                    call SaveInteger(udg_NzLedger,-25909,2,1+LoadInteger(udg_NzLedger,-25909,2))
                else
                    call VisualLog("cast"+I2S(ix),GetObjectName(raw))
                endif
                call RemoveUnit(dummy)
            endif
        endif
    elseif n<2337 then
        set ix=n-2217
        set actor=ix/2+1
        set slot=ModuloInteger(ix,2)
        set bank=-12100-actor
        set raw=LoadInteger(udg_NzLedger,bank,10+slot)
        if BlzGetAbilityIcon(raw)==LoadStr(udg_NzLedger,-25910,raw) then
            call SaveInteger(udg_NzLedger,-25909,12,1+LoadInteger(udg_NzLedger,-25909,12))
        endif
        set c=LoadUnitHandle(udg_NzLedger,-12000,actor)
        if c==null or GetWidgetLife(c)<=.405 then
            set c=CreateUnit(Player(5),'hfoo',x,y,0.)
            call SaveUnitHandle(udg_NzLedger,-12000,actor,c)
            call SaveInteger(udg_NzLedger,GetHandleId(c),-12000,actor)
        endif
        if c!=null then
            call SetUnitInvulnerable(c,true)
            call UnitAddAbility(c,LoadInteger(udg_NzLedger,bank,10+slot))
            call SetUnitX(c,x)
            call SetUnitY(c,y)
            set dummy=CreateUnit(Player(PLAYER_NEUTRAL_AGGRESSIVE),'hfoo',x+90.,y,180.)
            call PauseUnit(dummy,true)
            call BlzSetUnitMaxHP(dummy,200000)
            call SetWidgetLife(dummy,155000.)
            if LoadInteger(udg_NzLedger,bank,2+slot)>=6 then
                call SetUnitOwner(dummy,Player(5),false)
            endif
            call SaveReal(udg_NzLedger,bank,20+slot,0.)
            call SaveBoolean(udg_NzLedger,-25909,7,false)
            call SaveBoolean(udg_NzLedger,-25909,9,true)
            call SetUnitOwner(dummy,Player(PLAYER_NEUTRAL_AGGRESSIVE),false)
            if LoadInteger(udg_NzLedger,bank,2+slot)>=6 then
                call SetUnitOwner(dummy,GetOwningPlayer(c),false)
            endif
            if TownOrder(actor,slot,dummy) and LoadBoolean(udg_NzLedger,-25909,7) then
                call SaveInteger(udg_NzLedger,-25909,3,1+LoadInteger(udg_NzLedger,-25909,3))
            else
                call VisualLog("resident"+I2S(ix),I2S(actor)+" skill "+I2S(slot)+" caster "+GetUnitName(c)+" unit ability "+I2S(GetUnitAbilityLevel(c,LoadInteger(udg_NzLedger,bank,10+slot))))
            endif
            call SaveBoolean(udg_NzLedger,-25909,9,false)
            call RemoveUnit(dummy)
        endif
    elseif n<2476 then
        set ix=n-2337
        set raw=LoadInteger(udg_NzLedger,-25906,ix)
        if BlzGetAbilityIcon(raw)==LoadStr(udg_NzLedger,-25908,ix) then
            call SaveInteger(udg_NzLedger,-25909,5,1+LoadInteger(udg_NzLedger,-25909,5))
        endif
        set c=gg_unit_U000_0163
        if HaveSavedInteger(udg_NzLedger,raw,-22425) then
            set slot=LoadInteger(udg_NzLedger,GetHandleId(c),raw)
            call ProvinceImpact(c,raw,x+70.,y)
            if LoadInteger(udg_NzLedger,GetHandleId(c),raw)>slot then
                call SaveInteger(udg_NzLedger,-25909,6,1+LoadInteger(udg_NzLedger,-25909,6))
            endif
        elseif raw!='AzBK' and raw!='AzGT' and raw!='CFlb' then
            set dummy=CreateUnit(Player(PLAYER_NEUTRAL_AGGRESSIVE),'hfoo',x+75.,y,180.)
            call VisualResolve(c,dummy,raw,x+75.,y)
            call RemoveUnit(dummy)
        endif
    else
        call VisualLog("extra","Ainz resolver returns "+I2S(LoadInteger(udg_NzLedger,-25909,4))+" / 60; province casts "+I2S(LoadInteger(udg_NzLedger,-25909,6))+" / 122; extra button paths "+I2S(LoadInteger(udg_NzLedger,-25909,5))+" / 139; city paths "+I2S(LoadInteger(udg_NzLedger,-25909,12))+" / 120")
        call VisualLog("done","buttons "+I2S(LoadInteger(udg_NzLedger,-25909,1))+" / 2172; distinct officer casts with effect "+I2S(LoadInteger(udg_NzLedger,-25909,2))+"; city effect casts "+I2S(LoadInteger(udg_NzLedger,-25909,3))+" / 120")
        call PauseTimer(GetExpiredTimer())
        return
    endif
    call SaveInteger(udg_NzLedger,-25909,0,n+1)
    if ModuloInteger(n,200)==0 then
        call VisualLog("progress",I2S(n))
    endif
    set c=null
    set dummy=null
endfunction
'''
s=s.replace('function main takes',log+'\n'+'\n'.join(groups)+drive+'\nfunction main takes')
needle='    call RunInitializationTriggers(  )'
assert s.count(needle)==1
s=s.replace(needle,needle+'\n    call TimerStart(CreateTimer(),.08,true,function VisualAuditTick)')
qa=audit/'private-test';qa.mkdir(exist_ok=True)
t=qa/'war3map.j';t.write_bytes(s.replace('\n','\r\n').encode());compilej(t)
p=qa/'PresentationQA.w3x';shutil.copyfile(active,p)
h=opened(p,False)
try:assert add(h,str(t),b'war3map.j',0x80000200,2,2)
finally:cl(h)
print('Private replay ready.',label,sum(map(len,ids)),len(set(sum(ids[1:],[]))))

