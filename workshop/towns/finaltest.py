from pathlib import Path
d=Path(__file__).parent
f=d/'check.j';s=f.read_text().replace('exitwhen j>=28','exitwhen j>=LoadInteger(udg_NzLedger,-12045,16)').replace('t<=115','t<=3+4*LoadInteger(udg_NzLedger,-12045,16)').replace('t>=117','t>=7+4*LoadInteger(udg_NzLedger,-12045,16)').replace('+"/56 resident casts','+"/"+I2S(2*LoadInteger(udg_NzLedger,-12045,16))+" resident casts')
s=s.replace('        call AtlasChat("-visit 2")\n        call SetCameraField', '''        call AtlasTravel(LoadInteger(udg_NzLedger,-12046,9)+LoadInteger(udg_NzLedger,-12045,9)-1)
        call TSLog("west","Westwatch arrival "+R2S(GetUnitX(king)))
        call AtlasTravel(LoadInteger(udg_NzLedger,-12046,12)+LoadInteger(udg_NzLedger,-12045,12)-1)
        call TSLog("east","Eastwatch arrival "+R2S(GetUnitX(king)))
        call AtlasChat("-visit 2")
        call SetCameraField''',1)
s=s.replace('        set v=LoadUnitHandle(udg_NzLedger,-12700,11)\n        if v!=null', '''        if GetWidgetLife(u)<=.405 and IsUnitType(u,UNIT_TYPE_HERO) then
            call ReviveHero(u,LoadReal(udg_NzLedger,b,32),LoadReal(udg_NzLedger,b,33),false)
        endif
        set v=LoadUnitHandle(udg_NzLedger,-12700,11)
        if v!=null''')
# Run a specific triage scenario through the autonomous brain, without a requested art.
s=s.replace('    if ep>=13 and t>=', '''    if t==6+4*LoadInteger(udg_NzLedger,-12045,16) then
        set u=LoadUnitHandle(udg_NzLedger,-12000,3)
        set v=CreateUnit(Player(5),'hkni',GetUnitX(u)+50.,GetUnitY(u),0.)
        call SetWidgetLife(v,20.)
        call SaveReal(udg_NzLedger,-12103,20,0.)
        call TownThink(3,false,0)
        call TSLog("triage","Autonomous Lizie patient from 20 to "+R2S(GetWidgetLife(v)))
    endif
    if ep>=13 and t>=''')
f.write_text(s)

