from house_archive import *
prior=(H/'courtproof.j').read_text(encoding='utf8');p=H/'serviceproof.j';s=p.read_text(encoding='utf8')
def fn(name):return re.search(r'(?ms)^function '+name+r' takes .*?^endfunction',prior)[0]+'\n'
spy=(fn('EXLog')+fn('EXExpect')+fn('EXSpy')).replace('HouseholdCourt_','HouseholdService_').replace('if idx<1 or (idx!=current and current==0) then','if idx<1 or idx!=current then')
spy=spy.replace('    if idx==current then','    call SaveStr(udg_NzLedger,-9782,idx,LoadStr(udg_NzLedger,-9782,idx)+" "+GetObjectName(id)+"/"+GetUnitName(u)+"/"+I2S(phase))\n    if idx==current then')
s=s.replace('function EntResolveSpell takes',spy+'function EntResolveSpell takes').replace('        call CompanyCast(c,u,id,x,y)','        call EXSpy(c,u,id)\n        call CompanyCast(c,u,id,x,y)')
run=fn('EXRun').replace('            // Use the actual gate arrival position.', '''            set prep=CreateGroup()
            call GroupEnumUnitsInRange(prep,GetUnitX(u),GetUnitY(u),1450.,null)
            loop
                set post=FirstOfGroup(prep)
                exitwhen post==null
                call GroupRemoveUnit(prep,post)
                if GetOwningPlayer(post)==Player(5) and GetWidgetLife(post)>.405 then
                    call SetWidgetLife(post,BlzGetUnitMaxHP(post))
                    call SetUnitState(post,UNIT_STATE_MANA,BlzGetUnitMaxMana(post))
                    call UnitRemoveBuffs(post,false,true)
                endif
            endloop
            call DestroyGroup(prep)
            set prep=null
            call RemoveSavedHandle(udg_NzLedger,-9062,idx)
            call RemoveSavedReal(udg_NzLedger,-9066,0)
            call RemoveSavedReal(udg_NzLedger,-9066,1)''')
run=run.replace('    local unit post=null','    local group prep=null\n    local unit post=null').replace('    elseif tick==156 then', '''    elseif tick==156 then
        call EXLog("squadverified","26 home-field individual scenarios complete")
        call PauseTimer(GetExpiredTimer())
        return''')
run=run[:run.index('        return',run.index('elseif tick==156 then'))]+'        return\n    endif\nendfunction\n'
s=s.replace('function ServiceScene takes',run+'function ServiceScene takes')
s=s.replace('    call HouseEvidence("done","1 individually exercised")','''    call HouseEvidence("done","1 individually exercised")
    call RemoveUnit(foe)
    call EntCompany(false)
    call SetUnitPosition(scout,DepthX(5),28044.)
    call SetUnitPosition(fighter,DepthX(5)+120.,28044.)
    call SetUnitPosition(medic,DepthX(5)+240.,28044.)
    call SaveBoolean(udg_NzLedger,-21910,9,false)
    call TimerStart(CreateTimer(),1.35,true,function EXRun)''')
p=H/'homefield.j';p.write_bytes(enc(s));compilej(p);h=opened(root/'NewWorldQA-HouseholdService.w3x',False)
try:assert add(h,str(p),b'war3map.j',0x80000200,2,2)
finally:cl(h)

