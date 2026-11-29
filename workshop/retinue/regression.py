from pathlib import Path
root=Path(__file__).resolve().parent.parent
p=root/'retinue_build.py'
s=p.read_text().replace(" s=changefn(s,'InitTrig_Nazarick','    call DepthSeed()'",''' s=replace(s,'function NzCast takes nothing returns nothing','function EntResolveSpell takes nothing returns nothing')
 s=replace(s,'function WorldAudience takes',jf('NzCast','nothing',"""local boolean previous=LoadBoolean(udg_NzLedger,-9060,0)
call SaveBoolean(udg_NzLedger,-9060,0,true)
call EntResolveSpell()
call SaveBoolean(udg_NzLedger,-9060,0,previous)""")+'function WorldAudience takes')
 s=changefn(s,'InitTrig_Nazarick','    call DepthSeed()' ''').replace("'    call DepthSeed()' ,","'    call DepthSeed()',")
p.write_text(s)
p=root/'retinue_qa.py'
s=p.read_text().replace('    call CourtEquip(c,11)','''    call RemoveUnit(foe)
    set foe=CreateUnit(Player(PLAYER_NEUTRAL_AGGRESSIVE),'hkni',GetUnitX(c)+230.,GetUnitY(c),180.)
    call BlzSetUnitMaxHP(foe,1500000)
    call SetWidgetLife(foe,1500000.)
    call PauseUnit(foe,true)
    call SaveUnitHandle(udg_NzLedger,-9401,1,foe)
    call CourtEquip(c,11)''')
s=s.replace('if GetWidgetLife(patient)<3400.','if not LoadBoolean(udg_NzLedger,-9060,10) or GetWidgetLife(patient)<3400.')
s=s.replace('    call NzMuster()','''    call NzMuster()
    set j=0
    loop
        exitwhen j>=7
        set u=CreateUnit(Player(PLAYER_NEUTRAL_AGGRESSIVE),'hkni',GetUnitX(king)-650.+210.*j,GetUnitY(king)+560.,180.)
        call BlzSetUnitMaxHP(u,1000000)
        call SetWidgetLife(u,1000000.)
        call PauseUnit(u,true)
        set j=j+1
    endloop''')
p.write_text(s)
