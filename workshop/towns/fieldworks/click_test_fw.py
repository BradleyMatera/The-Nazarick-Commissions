from base_fw import *
p=base/'trial_fw.py';s=p.read_text()
s=s.replace('        call FWSignal(b,st)\n    elseif ph==3 then','''        if st==0 then
            call ClearSelection()
            call SelectUnit(site,true)
        endif
        call FWSignal(b,st)
    elseif ph==2 and st==0 then
        call FWLog("click"+I2S(j),I2S(LoadInteger(udg_NzLedger,-24510,92))+"|"+I2S(LoadInteger(udg_NzLedger,-11001,3))+"|"+I2S(GetUnitAbilityLevel(site,'Aloc')))
        call DialogDisplay(Player(5),LoadDialogHandle(udg_NzLedger,0,30),false)
        call ClearSelection()
    elseif ph==3 then''')
s=s.replace('for a,b in edits.items()', '''edits['    if work>=1 and work<=6 then']='    if work>=1 and work<=6 then\\n        call SaveInteger(udg_NzLedger,-24510,92,work)'
for a,b in edits.items()''')
p.write_text(s)

