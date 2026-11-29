from house_archive import *
q=(H/'HouseholdFinish.j').read_text(encoding='utf8')
# Restage the pre-existing officer fixture away from the wounded officers and
# civilians left by its preceding 18 battles. Keep the HP/mana, foe, ability
# and target assertions from those independent scenarios.
prior=(H/'courtproof.j').read_text(encoding='utf8')
def fn(name):
 return re.search(r'(?ms)^function '+name+r' takes .*?^endfunction',prior)[0]+'\n'
tag='HouseholdFinish'
spy=(fn('EXLog')+fn('EXExpect')+fn('EXSpy')).replace('HouseholdCourt_',tag+'_')
spy=spy.replace('if idx<1 or (idx!=current and current==0) then','if idx<1 or idx!=current then')
q=q.replace('function EntResolveSpell takes',spy+'function EntResolveSpell takes').replace('        call CompanyCast(c,u,id,x,y)','        call EXSpy(c,u,id)\n        call CompanyCast(c,u,id,x,y)')
k='    if c==scout or MarchLinked(c) then';q=q.replace(k,'    if scout!=null and scout!=c and LoadReal(udg_NzLedger,k,-9581)>NzClock() then\n        call SaveBoolean(udg_NzLedger,-9770,1,true)\n    endif\n'+k)
run=fn('EXRun').replace('        call DepthTravel(2)','''        call SetUnitX(king,17150.)
        call SetUnitY(king,-12000.)
        call SetWidgetLife(king,BlzGetUnitMaxHP(king))
        call SetUnitState(king,UNIT_STATE_MANA,BlzGetUnitMaxMana(king))''')
# Explicitly establish each encounter at a fresh test position and clear the focus
# target carried across from the last removed opponent. Rotate locations to keep
# the last test's AoEs and temporary summons out of range of the next patient.
run=run.replace('            call NzRecall(idx,false)','''            set x=14400.+2600.*ModuloInteger(idx,4)
            set y=-14200.+3000.*ModuloInteger(idx/4,2)
            call SetUnitX(king,x)
            call SetUnitY(king,y)
            call SetWidgetLife(king,BlzGetUnitMaxHP(king))
            call SetUnitState(king,UNIT_STATE_MANA,BlzGetUnitMaxMana(king))
            call RemoveSavedReal(udg_NzLedger,-9066,0)
            call RemoveSavedReal(udg_NzLedger,-9066,1)
            call RemoveSavedHandle(udg_NzLedger,-9062,idx)
            call NzRecall(idx,false)''')
run=run.replace('            call CourtEquip(u,0)','''            call SetUnitPathing(u,false)
            call SetUnitX(u,x+70.)
            call SetUnitY(u,y)
            call CourtEquip(u,0)''')
run=run.replace('        call RosterLog("handoff","Combat pair finished; starting 44 deployments")','        call EXLog("verified","26 individual encounters and mixed formation exercised")').replace('        call TimerStart(CreateTimer(),1.,true,function RosterRun)','')
# Keep the older visual QA start; move into the AI scenarios after the reference photos.
q=q.replace('function HouseEvidence takes',run+'function HouseEvidence takes').replace('    call HouseEvidence("done",I2S(n)+" individually exercised")','    call HouseEvidence("done",I2S(n)+" individually exercised")\n    call TimerStart(CreateTimer(),1.35,true,function EXRun)')
# The cosmetic pose harness's last soldier and summoned targets are no longer needed.
q=q.replace('    call HouseEvidence("done",','    call RemoveUnit(u)\n    call RemoveUnit(v)\n    call HouseEvidence("done",')
# Record a real tooltip from the new gallery cast button.
q=q.replace('    call HouseButton(72)\n','    call HouseButton(72)\n    call HouseEvidence("caption",BlzFrameGetText(VaultFrame(76)))\n')
p=H/'finaltrial.j';p.write_bytes(enc(q));compilej(p);h=opened(root/('NewWorldQA-'+tag+'.w3x'),False)
try:assert add(h,str(p),b'war3map.j',0x80000200,2,2)
finally:cl(h)

